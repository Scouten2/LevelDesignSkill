#!/usr/bin/env node
/* web_play.js: see and play a browser level from the command line.
 *
 *   node web_play.js run   <index.html|folder|url> --plan plan.json --out DIR   one scripted play-through
 *   node web_play.js bot   <index.html|folder|url> --script bot.js --out DIR    play it with code that can steer
 *   node web_play.js open  <index.html|folder|url> --session DIR [--blind]      start a level that waits for you
 *   node web_play.js send  --session DIR '[{"hold":["ArrowRight"],"ms":800},{"shot":"a"}]'
 *   node web_play.js close --session DIR
 *   node web_play.js perf  <index.html|folder|url> [--plan plan.json]           real-time frame times
 *
 * Needs Node 18+ and Playwright with Chromium. Time inside the page is virtual: the level only moves when
 * a step advances it, so you can look, think and act without dying, and long stretches run fast because
 * drawing is skipped until the frame you look at (--draw keeps it, for levels that paint onto a picture that
 * is never cleared). `perf` is the only mode that uses real time.
 * See --help for the steps.
 */
'use strict';
const fs = require('fs'), path = require('path'), http = require('http');
const { spawn } = require('child_process');
const { createRequire } = require('module');

const HELP = `Usage: node web_play.js run|bot|open|send|close|perf ...   (see the header of this file)

Options: --plan FILE  --out DIR  --session DIR  --size 1280x720  --dt 16.667 (ms per frame)
         --file (open by file:// as a double-click would)  --blind (session refuses "eval" and "until")
         --warmup 1000 (virtual ms run after loading)  --draw (draw every frame)
         --every 3000 (run and bot: a frame every 3 s of play, joined into film-N.png sheets)

Steps (a JSON array; keys are Playwright names: ArrowRight, Space, KeyF, ShiftLeft):
  {"hold":["ArrowRight","Space"],"ms":600}   hold keys while time advances, then release them
  {"down":["KeyD"]}  {"up":["KeyD"]}         press or release and leave it that way
  {"tap":"Space"}                            press for 80 ms (or "ms")
  {"wait":500}                               advance time
  {"click":[640,360]}  {"move":[x,y]}        mouse, in page pixels
  {"mouse":"down","ms":300}                  mouse button: "down" or "up", then advance ms
  {"look":[120,-20]}                         relative mouse look (works with pointer lock)
  {"shot":"name"}                            save name.png
  {"eval":"__level.state()"}                 evaluate and log an expression
  {"until":"__level.state().beat>=3","hold":["ArrowRight"],"timeout":20000}

Bot script (for moving platforms, companions, anything where fixed timings break). Real key presses:
  module.exports = async (g) => {
    await g.until(s => s.x > 300, ['ArrowRight']);                       // hold keys until true
    await g.until(s => s.on === 'lift', s => s.liftX > s.x ? ['ArrowRight'] : ['ArrowLeft'], { timeout: 9000 });
    await g.tap('KeyX', ['ArrowUp']); await g.adv(500); await g.shot('peak');
  };
  g.state() reads __level.state(); g.keys([...]) holds exactly those; g.adv(ms); g.tap(key, alsoHeld, ms);
  g.until(test, keys or state => keys, {timeout: 20000, step: 50}) throws if it times out; g.goto(beat);
  g.shot(name); g.log(...) (also printed live, to stderr); g.page is the Playwright page.
Exit codes: 0 ran clean, 1 page errors / blank frames / an "until" timed out, 2 bad usage or setup.`;

const fail = (m) => { console.error(m); process.exit(2); };
function parse(argv) {
  const o = { _: [] };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (['--blind', '--file', '--help', '--draw'].includes(a)) o[a.slice(2)] = true;
    else if (a.startsWith('--')) { if (argv[i + 1] === undefined) fail(`${a} needs a value`); o[a.slice(2)] = argv[++i]; }
    else o._.push(a);
  }
  return o;
}
function playwright() {
  for (const get of [() => require('playwright'), () => createRequire(path.join(process.cwd(), 'x.js'))('playwright')]) {
    try { return get(); } catch (e) { /* try the next place */ }
  }
  return fail('Playwright not found. In your project: npm i -D playwright && npx playwright install chromium');
}

/* Runs in the page before its own scripts. */
function virtualTime() {
  const RD = Date, base = RD.now(), realSet = window.setTimeout.bind(window);
  let now = 0, id = 1, raf = new Map(); const timers = new Map();
  performance.now = () => now;
  class VDate extends RD { constructor(...a) { if (a.length) super(...a); else super(base + now); } static now() { return base + now; } }
  window.Date = VDate;
  window.requestAnimationFrame = (cb) => { raf.set(++id, cb); return id; };
  window.cancelAnimationFrame = (i) => { raf.delete(i); };
  const add = (every) => (cb, ms = 0, ...a) => {
    if (typeof cb !== 'function') return 0;
    ms = Math.max(every ? 1 : 0, +ms || 0); timers.set(++id, { at: now + ms, cb, a, every: every ? ms : 0 }); return id;
  };
  window.setTimeout = add(false); window.setInterval = add(true);
  window.clearTimeout = window.clearInterval = (i) => { timers.delete(i); };
  let skip = false;
  for (const C of [window.WebGLRenderingContext, window.WebGL2RenderingContext]) {
    if (!C) continue;
    for (const n of ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced', 'drawRangeElements']) {
      const f = C.prototype[n]; if (f) C.prototype[n] = function (...a) { if (!skip) return f.apply(this, a); };
    }
  }
  const C2 = window.CanvasRenderingContext2D;   // only canvases on the page: off-page ones may be pictures baked once
  if (C2) for (const n of ['fill', 'stroke', 'fillRect', 'strokeRect', 'clearRect', 'drawImage', 'fillText', 'strokeText']) {
    const f = C2.prototype[n]; C2.prototype[n] = function (...a) { if (!skip || !this.canvas.isConnected) return f.apply(this, a); };
  }
  let locked = null;
  Object.defineProperty(document, 'pointerLockElement', { get: () => locked, configurable: true });
  Element.prototype.requestPointerLock = function () { locked = this; document.dispatchEvent(new Event('pointerlockchange')); return Promise.resolve(); };
  document.exitPointerLock = () => { locked = null; document.dispatchEvent(new Event('pointerlockchange')); };
  const guard = (f, ...a) => { try { f(...a); } catch (e) { window.reportError ? reportError(e) : console.error(e); } };
  window.__wp = {
    look(dx, dy) { (locked || document.querySelector('canvas') || document.body).dispatchEvent(new MouseEvent('mousemove', { bubbles: true, movementX: dx, movementY: dy })); },
    async advance(ms, dt, stop) {
      const end = now + ms; let n = 0;
      while (now < end - 1e-6) {
        const d = Math.min(dt, end - now); now += d;
        for (const [i, t] of [...timers].sort((a, b) => a[1].at - b[1].at)) {
          if (t.at > now || !timers.has(i)) continue;
          if (t.every) t.at = now + t.every; else timers.delete(i);
          guard(t.cb, ...t.a);
        }
        const last = now >= end - 1e-6; skip = !last && !window.__wpDraw;
        const q = raf; raf = new Map(); for (const cb of q.values()) guard(cb, now);
        await null;
        if (++n % 20 === 0) await new Promise((r) => realSet(r, 0));
        if (stop && n % 6 === 0 && (0, eval)(stop)) { skip = false; const p = raf; raf = new Map(); now += 1; for (const cb of p.values()) guard(cb, now); return { done: true, now }; }
      }
      skip = false;
      return { done: stop ? !!(0, eval)(stop) : true, now };
    },
  };
}

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.wasm': 'application/wasm', '.glb': 'model/gltf-binary',
  '.ogg': 'audio/ogg', '.mp3': 'audio/mpeg', '.wav': 'audio/wav' };
async function serve(target, asFile) {
  if (/^https?:/.test(target)) return { url: target, stop() {} };
  let p = path.resolve(target); if (!fs.existsSync(p)) fail(`No such file or folder: ${target}`);
  if (fs.statSync(p).isDirectory()) p = path.join(p, 'index.html');
  if (asFile) return { url: 'file://' + p, stop() {} };
  const root = path.dirname(p);
  const s = http.createServer((q, r) => {
    const f = path.normalize(path.join(root, decodeURIComponent(q.url.split('?')[0])));
    if ((f !== root && !f.startsWith(root + path.sep)) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
  });
  await new Promise((r) => s.listen(0, '127.0.0.1', r));
  return { url: `http://127.0.0.1:${s.address().port}/${path.basename(p)}`, stop: () => s.close() };
}

async function start(target, o, virtual = true) {
  const [width, height] = (o.size || '1280x720').split('x').map(Number);
  const srv = await serve(target, o.file), browser = await playwright().chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const page = await browser.newPage({ viewport: { width, height } }), errors = [];
  page.on('pageerror', (e) => errors.push('page error: ' + e.message));
  page.on('console', (m) => { if (m.type() === 'error' && !/favicon/.test(m.location().url || '')) errors.push('console: ' + m.text()); });
  page.on('requestfailed', (r) => errors.push('request failed: ' + r.url()));
  if (virtual) await page.addInitScript(virtualTime);
  if (o.draw) await page.addInitScript(() => { window.__wpDraw = true; });
  await page.goto(srv.url, { waitUntil: 'load' });
  const L = { page, errors, dt: +(o.dt || 16.667), out: o.out || o.session, blind: !!o.blind, shots: [], film: [], every: +(o.every || 0), next: 0, clock: 0, async stop() { await browser.close(); srv.stop(); } };
  if (virtual) { await page.waitForTimeout(300); await advance(L, +(o.warmup || 1000)); }
  return L;
}
async function advance(L, ms, stop) {
  let r = { done: !stop, now: L.clock };
  do {                                            // with --every, stop on each film frame
    const d = L.every ? Math.min(ms, Math.max(1, L.next - L.clock)) : ms;
    r = await L.page.evaluate(([m, t, s]) => window.__wp.advance(m, t, s), [d, L.dt, stop || null]);
    ms -= Math.max(d, r.now - L.clock); L.clock = r.now;
    if (L.every && L.clock >= L.next - 0.01) { L.next += L.every; L.film.push({ t: L.clock, png: await L.page.screenshot({ type: 'jpeg', quality: 80 }) }); }
  } while (ms > 0.01 && !(stop && r.done));
  return r;
}
const list = (k) => (Array.isArray(k) ? k : k ? [k] : []);

/* Facts about a frame, measured in a scratch page so the level is untouched. */
async function facts(L, png) {
  L.lab = L.lab || await L.page.context().browser().newPage();
  return L.lab.evaluate(async (u) => {
    const im = new Image(); im.src = u; await im.decode();
    const c = document.createElement('canvas'); c.width = 160; c.height = 90; const g = c.getContext('2d'); g.drawImage(im, 0, 0, 160, 90);
    const d = g.getImageData(0, 0, 160, 90).data, h = new Array(8).fill(0); let lo = 255, hi = 0;
    for (let i = 0; i < d.length; i += 4) { const y = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]; h[Math.min(7, y >> 5)]++; lo = Math.min(lo, y); hi = Math.max(hi, y); }
    const w = Math.min(800, im.width); c.width = w; c.height = Math.round(im.height * w / im.width); g.drawImage(im, 0, 0, c.width, c.height);
    return { range: Math.round(hi - lo), biggestTone: +(Math.max(...h) / 14400).toFixed(2), small: c.toDataURL('image/jpeg', 0.85) };
  }, 'data:image/png;base64,' + png.toString('base64'));
}

async function runSteps(L, steps) {
  const log = []; let ok = true;
  const { page } = L;
  for (const [i, s] of steps.entries()) {
    const seen = L.errors.length, e = { step: i, ...s };
    try {
      if (L.blind && (s.eval || s.until)) throw new Error('this session is blind: play from the pictures');
      if (s.until) {
        for (const k of list(s.hold)) await page.keyboard.down(k);
        const r = await advance(L, s.timeout || 20000, s.until);
        for (const k of list(s.hold)) await page.keyboard.up(k);
        e.reached = r.done; if (!r.done) ok = false;
      } else if (s.hold) {
        for (const k of list(s.hold)) await page.keyboard.down(k);
        await advance(L, s.ms || 300);
        for (const k of list(s.hold)) await page.keyboard.up(k);
        await advance(L, L.dt);
      } else if (s.down) for (const k of list(s.down)) await page.keyboard.down(k);
      else if (s.up) for (const k of list(s.up)) await page.keyboard.up(k);
      else if (s.tap) { await page.keyboard.down(s.tap); await advance(L, s.ms || 80); await page.keyboard.up(s.tap); await advance(L, L.dt); }
      else if (s.wait) await advance(L, s.wait);
      else if (s.click) { await page.mouse.click(...s.click); await advance(L, 50); }
      else if (s.move) { await page.mouse.move(...s.move); await advance(L, L.dt); }
      else if (s.mouse) { await page.mouse[s.mouse === 'up' ? 'up' : 'down'](); await advance(L, s.ms || L.dt); }
      else if (s.look) { await page.evaluate(([x, y]) => window.__wp.look(x, y), s.look); await advance(L, L.dt); }
      else if (s.eval) e.value = await page.evaluate(s.eval);
      else if (s.shot) {
        const name = String(s.shot).replace(/[^\w.-]/g, '_').replace(/\.png$/, '') + '.png';
        const png = await page.screenshot({ path: path.join(L.out, name) });
        const { small, ...f } = await facts(L, png); e.file = path.join(L.out, name); Object.assign(e, f);
        if (f.range < 8) { e.warning = 'blank or single-tone frame'; ok = false; }
        L.shots.push({ name, u: small });        // small copies: sheets of full-size grainy frames can crash the browser
      } else throw new Error('unknown step');
    } catch (x) { e.error = x.message.split('\n')[0]; ok = false; }
    if (L.errors.length > seen) e.pageErrors = L.errors.slice(seen);
    log.push(e);
  }
  return { ok: ok && !L.errors.length, log, pageErrors: [...new Set(L.errors)] };
}

/* All shots in play order: colour, greyscale (value structure) and a blurred thumbnail (focal point).
 * More than 12 shots become plain colour grids of 24, which stay readable (contact-1.png, contact-2.png...). */
async function contactSheet(L) {
  if (!L.shots.length) return null;
  if (L.shots.length > 12) return grids(L, L.shots.map((s) => ({ label: s.name, u: s.u })), 'contact');
  const p = await L.page.context().browser().newPage({ viewport: { width: 1240, height: 400 } });
  await p.setContent('<body style="margin:12px;background:#777;font:13px sans-serif">' + L.shots.map((s) => {
    const u = s.u;
    return `<div style="margin-bottom:10px">${s.name}<br><img src="${u}" width=560><img src="${u}" width=400 style="filter:grayscale(1);margin:0 8px"><img src="${u}" width=210 style="filter:blur(5px)"></div>`;
  }).join('') + '</body>');
  const f = path.join(L.out, 'contact.png'); await p.screenshot({ path: f, fullPage: true }); await p.close(); return f;
}

const filmSheets = (L) => grids(L, L.film.map((f) => ({ label: (f.t / 1000).toFixed(0) + ' s', u: 'data:image/jpeg;base64,' + f.png.toString('base64') })), 'film');
async function grids(L, pics, base) {
  const out = [], per = 24;
  for (let i = 0; i < pics.length; i += per) {
    const p = await L.page.context().browser().newPage({ viewport: { width: 1640, height: 400 } });
    await p.setContent('<body style="margin:8px;background:#222;color:#ddd;font:13px sans-serif">' + pics.slice(i, i + per).map((x) =>
      `<div style="display:inline-block;margin:3px">${x.label}<br><img width=396 src="${x.u}"></div>`).join('') + '</body>');
    const f = path.join(L.out, `${base}-${out.length + 1}.png`); await p.screenshot({ path: f, fullPage: true }); await p.close(); out.push(f);
  }
  return out;
}

/* A script that reads the level's state and decides what to press. */
async function runBot(L, script) {
  const log = [], t0 = L.clock, held = new Set(), { page } = L, r = { ok: true };
  const step = async (s) => { const x = await runSteps(L, [s]); if (!x.log[0] || x.log[0].error) throw new Error(x.log[0].error); if (x.log[0].warning) { r.ok = false; log.push(x.log[0]); } return x.log[0]; };
  const g = {
    page,
    state: () => page.evaluate(() => window.__level.state()),
    goto: (b) => page.evaluate((v) => window.__level.goto(v), b).then(() => advance(L, 100)),
    log: (...a) => { const e = { t: +((L.clock - t0) / 1000).toFixed(1), msg: a.length === 1 ? a[0] : a }; log.push(e); console.error(`${e.t}s ${JSON.stringify(e.msg)}`); },
    adv: (ms) => advance(L, ms),
    shot: (name) => step({ shot: name }),
    async keys(ks) {
      for (const k of [...held]) if (!ks.includes(k)) { await page.keyboard.up(k); held.delete(k); }
      for (const k of ks) if (!held.has(k)) { await page.keyboard.down(k); held.add(k); }
    },
    async tap(k, also = [], ms = 80) { await g.keys([...also, k]); await advance(L, ms); await g.keys(also); await advance(L, L.dt); },
    async until(test, keys = [], { timeout = 20000, step: dt = 50 } = {}) {
      for (const end = L.clock + timeout; ;) {
        const s = await g.state(); if (test(s)) return s;
        if (L.clock >= end) throw new Error(`until ${String(test).slice(0, 120)} timed out after ${timeout} ms at ${JSON.stringify(s).slice(0, 400)}`);
        await g.keys(typeof keys === 'function' ? keys(s) : keys); await advance(L, dt);
      }
    },
  };
  try { await require(path.resolve(script))(g); } catch (e) { r.ok = false; r.error = e.message; try { await step({ shot: 'failed_here' }); } catch (x) { /* page gone */ } }
  return { ok: r.ok && !L.errors.length, seconds: +((L.clock - t0) / 1000).toFixed(1), error: r.error, log, pageErrors: [...new Set(L.errors)] };
}

const readSteps = (t) => { try { const s = JSON.parse(t); if (!Array.isArray(s)) throw new Error('expected a JSON array of steps'); return s; } catch (e) { return fail('Bad steps: ' + e.message); } };
const post = (port, body) => new Promise((res, rej) => {
  const q = http.request({ host: '127.0.0.1', port, method: 'POST', path: '/' }, (r) => { let d = ''; r.on('data', (c) => (d += c)); r.on('end', () => res(d)); });
  q.on('error', rej); q.end(body);
});

async function main() {
  const o = parse(process.argv.slice(2)), [cmd, target] = o._;
  if (o.help || !cmd) { console.log(HELP); return process.exit(o.help ? 0 : 2); }
  if (cmd === 'run' || cmd === 'bot') {
    if (!target || !(cmd === 'run' ? o.plan : o.script)) fail(`${cmd} needs a page and ${cmd === 'run' ? '--plan' : '--script'} FILE`);
    o.out = path.resolve(o.out || 'web_play_out'); fs.mkdirSync(o.out, { recursive: true });
    const steps = cmd === 'run' && readSteps(fs.readFileSync(o.plan, 'utf8')), L = await start(target, o);
    const r = cmd === 'run' ? await runSteps(L, steps) : await runBot(L, o.script);
    try { r.contactSheet = await contactSheet(L); if (L.film.length) r.film = await filmSheets(L); } catch (e) { r.sheetError = e.message.split('\n')[0]; }   // never lose the log over a picture
    await L.stop().catch(() => {});
    console.log(JSON.stringify(r, null, 1)); return process.exit(r.ok ? 0 : 1);
  }
  if (cmd === 'open') {
    if (!target || !o.session) fail('open needs a page and --session DIR');
    const dir = path.resolve(o.session), info = path.join(dir, 'session.json'); fs.mkdirSync(dir, { recursive: true });
    if (fs.existsSync(info)) fail(`${info} exists: close that session first, or delete the file if it is dead`);
    const err = fs.openSync(path.join(dir, 'session.log'), 'w');
    const kid = spawn(process.execPath, [__filename, 'daemon', ...process.argv.slice(3)], { detached: true, stdio: ['ignore', err, err] });
    let dead = false; kid.on('exit', () => { dead = true; });
    for (let i = 0; i < 600 && !fs.existsSync(info) && !dead; i++) await new Promise((r) => setTimeout(r, 100));
    if (!fs.existsSync(info)) fail('The session did not start:\n' + fs.readFileSync(path.join(dir, 'session.log'), 'utf8'));
    kid.unref(); console.log(`Session ready. Send steps with: send --session ${o.session} '[{"shot":"start"}]'`); return process.exit(0);
  }
  if (cmd === 'daemon') {
    const dir = path.resolve(o.session), info = path.join(dir, 'session.json'); o.session = dir; o.out = dir;
    const L = await start(target, o); let idle;
    const quit = async () => { fs.rmSync(info, { force: true }); await L.stop(); process.exit(0); };
    const arm = () => { clearTimeout(idle); idle = setTimeout(quit, 45 * 60e3); };
    let chain = Promise.resolve();
    const s = http.createServer((q, r) => { let d = ''; q.on('data', (c) => (d += c)); q.on('end', () => { chain = chain.then(async () => {
      arm(); if (d === 'close') { r.end('closed'); setTimeout(quit, 50); return; }
      const n = L.errors.length, x = await runSteps(L, JSON.parse(d)); x.pageErrors = L.errors.slice(n); x.ok = x.log.every((e) => !e.error && e.reached !== false) && !x.pageErrors.length; r.end(JSON.stringify(x, null, 1));
    }).catch((e) => r.end(JSON.stringify({ ok: false, error: e.message }))); }); });
    s.listen(0, '127.0.0.1', () => { fs.writeFileSync(info, JSON.stringify({ port: s.address().port, pid: process.pid })); arm(); });
    return undefined;
  }
  if (cmd === 'send' || cmd === 'close') {
    if (!o.session) fail(`${cmd} needs --session DIR`);
    const f = path.join(path.resolve(o.session), 'session.json'); if (!fs.existsSync(f)) fail('No open session there');
    const { port } = JSON.parse(fs.readFileSync(f, 'utf8'));
    if (cmd === 'send' && !o._[1] && !o.plan) fail('send needs a JSON array of steps, or --plan FILE');
    const body = cmd === 'close' ? 'close' : JSON.stringify(readSteps(o.plan ? fs.readFileSync(o.plan, 'utf8') : o._[1]));
    const r = await post(port, body).catch(() => fail('The session is not answering; delete ' + f + ' and open it again')); console.log(r);
    return process.exit(cmd === 'close' || JSON.parse(r).ok ? 0 : 1);
  }
  if (cmd === 'perf') {
    if (!target) fail('perf needs a page');
    const L = await start(target, o, false), { page } = L;
    await page.evaluate(() => { const t = []; let p = performance.now(); (function f() { const n = performance.now(); t.push(n - p); p = n; requestAnimationFrame(f); })(); window.__ft = t; });
    for (const s of o.plan ? readSteps(fs.readFileSync(o.plan, 'utf8')) : [{ hold: ['ArrowRight'], ms: 4000 }]) {
      const ks = list(s.hold || s.tap); for (const k of ks) await page.keyboard.down(k);
      await page.waitForTimeout(Math.min(s.ms || s.wait || 100, 10000)); for (const k of ks) await page.keyboard.up(k);
    }
    const t = (await page.evaluate(() => window.__ft)).slice(5).sort((a, b) => a - b), q = (x) => +(t[Math.floor(t.length * x)] || 0).toFixed(1);
    await L.stop(); console.log(JSON.stringify({ frames: t.length, p50ms: q(0.5), p95ms: q(0.95), worstMs: q(0.999), note: 'a machine without a GPU renders in software; compare versions, not absolute numbers', pageErrors: L.errors }, null, 1));
    return process.exit(L.errors.length ? 1 : 0);
  }
  return fail(`Unknown command ${cmd}\n${HELP}`);
}
main().catch((e) => fail(e.stack || String(e)));
