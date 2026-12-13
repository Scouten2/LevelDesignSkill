"""Generate the three course specs (jump_links.py format) from relative placements,
plus plan and profile views drawn from the same coordinates."""
import sys, os

KIT = """## Kit

| Kit | Value |
|---|---|
| units | u |
| player_width | 32 |
| player_height | 72 |
| damage_fall | 210 |
| lethal_fall | 655 |
| fall_from | apex |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 240 | 56 | | | |
| cj | 240 | 65 | | | yes |
"""

DIRS = {"+x": (1, 0), "-x": (-1, 0), "+y": (0, 1), "-y": (0, -1)}


class Course:
    def __init__(self, name):
        self.name = name
        self.nodes = []   # dict id, role, sx, sy, x, y, z, note
        self.links = []   # dict
        self.byid = {}

    def node(self, nid, role, sx, sy, x, y, z, note=""):
        n = dict(id=nid, role=role, sx=sx, sy=sy, x=x, y=y, z=z, note=note)
        self.nodes.append(n)
        self.byid[nid] = n
        return n

    def place(self, nid, frm, d, gap, rise, sx, sy, lat=0, role="", move="jump",
              fail="", note="", window="", link=True, linknote=""):
        p = self.byid[frm]
        ax, ay = DIRS[d]
        if ax:
            x = p["x"] + ax * (p["sx"] / 2 + gap + sx / 2)
            y = p["y"] + lat
        else:
            y = p["y"] + ay * (p["sy"] / 2 + gap + sy / 2)
            x = p["x"] + lat
        n = self.node(nid, role, sx, sy, x, y, p["z"] + rise, note)
        n["vis"] = [frm]
        if link:
            self.link(frm, nid, move, fail, window=window, note=linknote)

    def link(self, a, b, move="jump", fail="", window="", note="", d=""):
        self.links.append(dict(a=a, b=b, move=move, fail=fail, window=window, note=note, d=d))

    def md(self, header):
        out = [header, KIT, "## Nodes", "",
               "| Node | Role | Landing | X | Y | Z | Visible from | Note |",
               "|---|---|---|---|---|---|---|---|"]
        for n in self.nodes:
            vis = list(n.get("vis", []))
            if "goal" in n["role"]:
                vis.append("S")
            out.append("| %s | %s | %dx%d | %d | %d | %d | %s | %s |" % (
                n["id"], n["role"], n["sx"], n["sy"], n["x"], n["y"], n["z"], ", ".join(vis), n["note"]))
        out += ["", "## Links", "",
                "| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        for l in self.links:
            cam = "" if l["move"] in ("ladder", "walk", "blocked", "drop") else "first-person"
            out.append("| %s | %s | %s | | | %s | %s | %s | %s | %s |" % (
                l["a"], l["b"], l["move"], cam, l["fail"], l["d"], l["window"], l["note"]))
        return "\n".join(out) + "\n"

    def plan(self, scale=32):
        xs = [n["x"] - n["sx"] / 2 for n in self.nodes] + [n["x"] + n["sx"] / 2 for n in self.nodes]
        ys = [n["y"] - n["sy"] / 2 for n in self.nodes] + [n["y"] + n["sy"] / 2 for n in self.nodes]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        W = int((x1 - x0) / scale) + 1
        H = int((y1 - y0) / scale) + 1
        grid = [[" "] * W for _ in range(H)]
        for i, n in enumerate(self.nodes):
            c = n["id"]
            ca = int((n["x"] - n["sx"] / 2 - x0) / scale)
            cb = int((n["x"] + n["sx"] / 2 - x0) / scale) - 1
            ra = int((y1 - (n["y"] + n["sy"] / 2)) / scale)
            rb = int((y1 - (n["y"] - n["sy"] / 2)) / scale) - 1
            for r in range(ra, max(ra, rb) + 1):
                for col in range(ca, max(ca, cb) + 1):
                    grid[r][col] = "#"
            label = c[:max(1, cb - ca + 1)]
            rm = (ra + max(ra, rb)) // 2
            for k, ch in enumerate(label):
                if ca + k < W:
                    grid[rm][ca + k] = ch
        lines = ["".join(r).rstrip() for r in grid]
        return "\n".join(lines), (x0, y1)


def easy():
    c = Course("kz_watertower")
    c.node("S", "start", 256, 256, -640, -640, 0, "start pad; tank visible overhead")
    f1 = "respawn S"
    c.place("A1", "S", "+x", 64, 16, 128, 128, fail=f1, note="crate")
    c.place("A2", "A1", "+x", 96, 16, 128, 128, lat=32, fail=f1, note="crate")
    c.place("A3", "A2", "+x", 96, 16, 128, 128, lat=-32, fail=f1, note="crate")
    c.place("CP1", "A3", "+x", 96, 16, 256, 256, role="checkpoint", fail=f1, note="pump house roof")
    c.place("B0", "CP1", "+y", 0, 160, 128, 192, move="ladder", note="scaffold landing (ladder 1)")
    f2 = "respawn CP1"
    c.place("B1", "B0", "+y", 96, 0, 128, 128, fail=f2, note="scaffold board")
    c.place("B2", "B1", "+y", 104, 16, 128, 128, lat=-32, fail=f2, note="scaffold board")
    c.place("B3", "B2", "+y", 80, 24, 128, 128, lat=32, fail=f2, note="scaffold board, +24 step")
    c.place("CP2", "B3", "+y", 96, 0, 256, 256, role="checkpoint", fail=f2, note="leg platform NE")
    c.place("C0", "CP2", "-x", 0, 160, 192, 128, move="ladder", note="catwalk end (ladder 2)")
    f3 = "respawn CP2"
    c.place("C1", "C0", "-x", 96, 16, 128, 128, fail=f3, note="pipe bracket")
    c.place("C2", "C1", "-x", 104, 0, 128, 128, lat=32, fail=f3, note="pipe bracket")
    c.place("C3", "C2", "-x", 96, 16, 128, 128, lat=-32, fail=f3, note="pipe bracket")
    c.place("CP3", "C3", "-x", 96, 16, 256, 256, role="checkpoint", fail=f3, note="leg platform NW")
    f4 = "respawn CP3"
    c.place("D1", "CP3", "-y", 96, 16, 128, 128, fail=f4, note="gantry")
    c.place("D2", "D1", "-y", 104, 16, 128, 128, fail=f4, note="gantry")
    c.place("RING", "D2", "+x", 0, 176, 256, 128, move="ladder", role="rest", note="tank ring walkway (ladder 3)")
    c.place("GOAL", "RING", "+x", 0, 64, 256, 256, move="ladder", role="goal", note="tank roof, end timer (ladder 4)")
    return c


def medium():
    c = Course("kz_organ")
    c.node("S", "start", 256, 256, 0, 0, 0, "start pad facing the organ")
    f = "respawn S"
    # gym staircase: plain, tighter plain, collared (cj only)
    c.place("G1", "S", "+x", 96, 32, 96, 128, fail=f, note="plain pipe +32")
    c.place("G2", "G1", "+x", 64, 44, 96, 128, fail=f, note="plain pipe +44: plain jump still clears")
    c.place("G3", "G2", "+x", 64, 60, 96, 128, move="cj", fail=f, note="brass collar: +60, crouch-jump only")
    c.place("CP1", "G3", "+x", 96, 0, 256, 256, role="checkpoint", fail=f, note="console bench")
    f = "respawn CP1"
    c.place("K1", "CP1", "+y", 144, 0, 128, 96, fail=f, note="manual key")
    c.place("K2", "K1", "+y", 160, 0, 128, 96, lat=48, fail=f, note="manual key")
    c.place("K3", "K2", "+y", 176, 0, 128, 96, lat=-48, fail=f, note="manual key")
    c.place("K4", "K3", "+y", 150, 16, 128, 96, fail=f, note="manual key, +16")
    c.place("CP2", "K4", "+y", 120, 0, 256, 256, role="checkpoint", fail=f, note="music desk")
    f = "respawn CP2"
    c.place("P1", "CP2", "+y", 96, 60, 96, 96, move="cj", fail=f, note="collared pipe")
    c.place("P2", "P1", "+y", 150, 32, 96, 96, lat=32, fail=f, note="plain pipe +32")
    c.place("P3", "P2", "+y", 112, 60, 96, 96, move="cj", fail=f, note="collared pipe")
    c.place("P4", "P3", "+y", 160, 0, 96, 96, lat=-32, fail=f, note="pipe")
    c.place("CP3", "P4", "+y", 96, 0, 192, 256, role="checkpoint", fail=f, note="pipe shade")
    c.place("L1", "CP3", "-x", 0, 192, 128, 256, move="ladder", note="swell box roof (ladder up the case)")
    f = "respawn CP3"
    c.place("W1", "L1", "-x", 210, -64, 128, 128, fail=f, note="downward leap onto the tower pipes")
    c.place("W2", "W1", "-y", 184, 0, 96, 128, fail=f, note="pipe")
    c.place("W3", "W2", "-y", 120, 60, 96, 96, move="cj", fail=f, note="collared pipe")
    c.place("GOAL", "W3", "-y", 184, 0, 256, 256, role="goal", fail=f, note="great pipe top, end timer")
    c.link("L1", "W2", "jump", "respawn CP3", note="optional shortcut: skips W1")
    return c


def hard():
    c = Course("kz_twin_cranes")
    c.node("S", "start", 256, 256, 0, 0, 0, "start pad at the foot of tower A")
    f = "respawn S"
    c.place("A1", "S", "+y", 116, 60, 64, 64, move="cj", fail=f, note="scaffold ledge")
    c.place("A2", "A1", "+y", 188, 0, 64, 64, lat=48, fail=f, note="scaffold ledge")
    c.place("A3", "A2", "+y", 118, 60, 64, 64, move="cj", fail=f, note="scaffold ledge")
    c.place("A4", "A3", "+y", 120, 60, 64, 64, lat=-48, move="cj", fail=f, note="scaffold ledge")
    c.place("A5", "A4", "+y", 190, 0, 48, 64, fail=f, note="pipe end, 48 wide")
    c.place("CP1", "A5", "+y", 120, 32, 192, 192, role="checkpoint", fail=f, note="tower A deck")
    f = "respawn CP1"
    c.place("B1", "CP1", "+x", 250, -96, 64, 96, fail=f, note="tower B beam, 96 lower")
    c.place("B2", "B1", "-y", 188, 0, 64, 64, fail=f, window="1.2", note="sinking board")
    c.place("B3", "B2", "-y", 190, 0, 64, 64, lat=32, fail=f, window="1.2", note="sinking board")
    c.place("B4", "B3", "-y", 172, 16, 64, 64, lat=-32, fail=f, window="1.2", note="sinking board")
    c.place("B5", "B4", "-y", 100, 0, 128, 128, fail=f, note="ladder foot")
    c.place("B6", "B5", "-y", 0, 256, 128, 96, move="ladder", note="top of ladder")
    c.place("B7", "B6", "-y", 120, 60, 64, 64, move="cj", fail=f, note="collared ledge")
    c.place("CP2", "B7", "-y", 160, 0, 192, 192, role="checkpoint", fail=f, note="tower B deck")
    f = "respawn CP2"
    c.place("C1", "CP2", "-x", 248, -96, 96, 48, fail=f, note="tower A boom tip, 48 wide")
    c.place("C2", "C1", "-x", 120, 60, 64, 64, move="cj", fail=f, note="collared ledge")
    c.place("C3", "C2", "-x", 190, 0, 64, 64, lat=-48, fail=f, note="ledge")
    c.place("C4", "C3", "-x", 118, 60, 64, 48, move="cj", fail=f, note="collared pipe, 48 wide")
    c.place("C5", "C4", "+y", 172, 16, 64, 64, fail=f, note="jib ledge, +16")
    c.place("GOAL", "C5", "+y", 120, 60, 192, 192, move="cj", role="goal", fail=f, note="crane cab roof, end timer")
    c.link("CP1", "B2", "jump", "respawn CP1", note="optional expert line: skips the beam")
    for a in ("A1", "A2", "A3", "A4", "A5"):
        for b in ("B1", "B2", "B3", "B4", "B5"):
            c.link(a, b, "blocked", note="debris netting on tower A's east face")
    return c


def write(c, header, path):
    with open(path, "w") as fh:
        fh.write(c.md(header))


if __name__ == "__main__":
    outdir = sys.argv[1]
    for fn, c, h in ((easy, None, "# Easy"), (medium, None, "# Medium"), (hard, None, "# Hard")):
        c = fn()
        write(c, h + " " + c.name + "\n", os.path.join(outdir, c.name + ".md"))
        p, origin = c.plan()
        with open(os.path.join(outdir, c.name + ".plan.txt"), "w") as fh:
            fh.write("origin top-left = (%d,%d); 1 char = 32u; +x right, +y up\n" % origin)
            fh.write(p + "\n")
            for n in c.nodes:
                fh.write("%-5s z=%4d  %dx%d  (%d,%d)\n" % (n["id"], n["z"], n["sx"], n["sy"], n["x"], n["y"]))
