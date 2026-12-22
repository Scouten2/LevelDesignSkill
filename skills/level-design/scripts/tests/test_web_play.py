"""web_play.js: needs node, Playwright and Chromium; skipped where they are missing."""
import json, shutil, subprocess, tempfile, unittest
from pathlib import Path

JS = Path(__file__).resolve().parent.parent / "web_play.js"
PAGE = """<canvas id=c width=320 height=180></canvas><script>
const g=c.getContext('2d');let x=0,k={},last=performance.now();
onkeydown=e=>k[e.code]=1;onkeyup=e=>k[e.code]=0;
function f(t){const d=(t-last)/1000;last=t;if(k.ArrowRight)x+=5*d;g.fillStyle='#113';g.fillRect(0,0,320,180);g.fillStyle='#fc4';g.fillRect(x*10,80,20,20);requestAnimationFrame(f)}
requestAnimationFrame(f);window.__level={state:()=>({x})};%s</script>"""


def ready():
    if not shutil.which("node"):
        return False
    p = subprocess.run(["node", "-e", "require('fs').accessSync(require('playwright').chromium.executablePath())"], capture_output=True)
    return p.returncode == 0


@unittest.skipUnless(ready(), "node + playwright not available")
class WebPlay(unittest.TestCase):
    def run_plan(self, steps, extra=""):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "index.html").write_text(PAGE % extra)
            (d / "plan.json").write_text(json.dumps(steps))
            p = subprocess.run(["node", str(JS), "run", str(d), "--plan", str(d / "plan.json"), "--out", str(d / "o")],
                               capture_output=True, text=True, timeout=60)
            return p.returncode, json.loads(p.stdout)

    def test_virtual_time_is_exact_and_shot_taken(self):
        code, r = self.run_plan([{"hold": ["ArrowRight"], "ms": 1000}, {"eval": "__level.state().x"}, {"shot": "a"}])
        self.assertEqual(code, 0, r)
        self.assertAlmostEqual(r["log"][1]["value"], 5, places=1)
        self.assertGreater(r["log"][2]["range"], 50)

    def test_until_timeout_fails(self):
        code, r = self.run_plan([{"until": "__level.state().x>99", "timeout": 500}])
        self.assertEqual((code, r["log"][0]["reached"]), (1, False))

    def test_page_error_fails(self):
        code, r = self.run_plan([{"wait": 100}], "throw new Error('boom')")
        self.assertEqual(code, 1)
        self.assertTrue(any("boom" in e for e in r["pageErrors"]))

    def bot(self, code, *extra):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        d = Path(t.name)
        (d / "index.html").write_text(PAGE % "")
        (d / "bot.js").write_text("module.exports=async g=>{%s}" % code)
        p = subprocess.run(["node", str(JS), "bot", str(d), "--script", str(d / "bot.js"), "--out", str(d / "o"), *extra],
                           capture_output=True, text=True, timeout=60)
        return p.returncode, json.loads(p.stdout), sorted(x.name for x in (d / "o").iterdir())

    def test_bot_steers_on_state_and_films(self):
        code, r, files = self.bot("const s=await g.until(s=>s.x>4,s=>s.x<9?['ArrowRight']:[]);await g.keys([]);"
                                  "await g.adv(1000);g.log((await g.state()).x);await g.shot('end')", "--every", "500")
        self.assertEqual(code, 0, r)
        self.assertTrue(4 < r["log"][0]["msg"] < 4.5, r)
        self.assertIn("film-1.png", files)
        self.assertIn("end.png", files)

    def test_bot_timeout_fails_with_picture(self):
        code, r, files = self.bot("await g.until(s=>s.x>99,['ArrowRight'],{timeout:400})")
        self.assertEqual(code, 1)
        self.assertIn("timed out", r["error"])
        self.assertIn("failed_here.png", files)

    def test_usage(self):
        self.assertEqual(subprocess.run(["node", str(JS), "run"], capture_output=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()
