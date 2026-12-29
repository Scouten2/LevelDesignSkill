"""Tests for rule_solve.py. Run from the skill root:
python3 -I -m unittest discover -s scripts/tests -p 'test_rule_solve.py'
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(HERE)
SOLVE = os.path.join(SCRIPTS, "rule_solve.py")
RULES = os.path.join(HERE, "fixtures", "rules")
PUZ = os.path.join(HERE, "fixtures", "puzzle")
ICE = os.path.join(RULES, "ice_rules.py")
NOICE = os.path.join(RULES, "noice_rules.py")
OPT_TWO_BOX = "URUULDULLDRRURD"


def run(args):
    p = subprocess.run([sys.executable, "-I", SOLVE] + args, capture_output=True, text=True, timeout=120)
    return p.returncode, p.stdout, p.stderr


def run_json(args):
    code, out, err = run(args + ["--json"])
    return code, json.loads(out)


class RuleSolveTests(unittest.TestCase):
    def test_template_matches_fixture(self):
        with open(os.path.join(SCRIPTS, "..", "assets", "rule-solve-template.py")) as a, open(ICE) as b:
            self.assertEqual(a.read(), b.read(), "fixture ice_rules.py must be a copy of the template")

    def test_solvable_metrics(self):
        code, r = run_json([ICE, os.path.join(PUZ, "two_box.txt")])
        self.assertEqual(code, 0)
        lv = r["levels"][0]
        self.assertEqual(lv["status"], "solvable")
        self.assertEqual(lv["optimal"], 15)
        self.assertEqual(lv["optimal_count"], 2)
        self.assertGreater(lv["dead_fraction"], 0.5)
        self.assertGreater(lv["trap_exposure"], 0)
        self.assertEqual(r["result"], "PASS")

    def test_first_lesson(self):
        for text, bad in (("######\n#@$-.#\n######\n", False), ("######\n#----#\n#@$.-#\n#----#\n######\n", True)):
            with tempfile.TemporaryDirectory() as d:
                p = os.path.join(d, "l.txt")
                with open(p, "w") as f:
                    f.write(text)
                code, r = run_json([ICE, p, p, "--first-lesson"])
            self.assertEqual(code, 0)
            self.assertEqual(r["levels"][0]["first_lesson"]["can_be_ruined"], bad)
            self.assertNotIn("first_lesson", r["levels"][1])      # only the first level is the lesson
            self.assertEqual(bool([w for w in r["levels"][0]["warns"] if "first lesson" in w]), bad)

    def test_explorer_and_costly_choices(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            lv = os.path.join(d, "corridor.txt")
            with open(lv, "w") as f:
                f.write("############\n#@--$-----.#\n############\n")
            code, r = run_json([ICE, lv])
            lvr = r["levels"][0]
            corridor_rate = lvr["explorer_solve_rate"]
            self.assertGreater(corridor_rate, 0.0)                      # a corridor is stumbled through
        code, r = run_json([ICE, os.path.join(PUZ, "two_box.txt")])
        lvr = r["levels"][0]
        self.assertGreater(lvr["costly_choices"], 0)                 # pushes can lose the level
        self.assertLess(lvr["explorer_solve_rate"], corridor_rate)
        self.assertLess(lvr["explorer_solve_rate"], 0.10)
        self.assertFalse(any("explorer" in w for w in lvr["warns"]))

    def test_unsolvable(self):
        code, r = run_json([ICE, os.path.join(PUZ, "unsolvable_corner.txt")])
        self.assertEqual(code, 1)
        self.assertEqual(r["levels"][0]["status"], "unsolvable")

    def test_ice_slide_and_without(self):
        code, r = run_json([ICE, os.path.join(PUZ, "ice_box_slide.txt"), "--without", NOICE])
        lv = r["levels"][0]
        self.assertEqual(lv["optimal"], 1)
        self.assertEqual(lv["without"]["status"], "solvable")
        self.assertEqual(code, 1)  # solvable without the mechanic -> fail

    def test_intended_legal_optimal(self):
        code, r = run_json([ICE, os.path.join(PUZ, "two_box.txt"), "--intended", OPT_TWO_BOX])
        self.assertEqual(code, 0)
        self.assertTrue(r["levels"][0]["intended"]["wins"])

    def test_intended_illegal(self):
        code, r = run_json([ICE, os.path.join(PUZ, "two_box.txt"), "--intended", "UUU"])
        self.assertEqual(code, 1)
        self.assertFalse(r["levels"][0]["intended"]["legal"])

    def test_shortcut_fail_and_warn(self):
        code, r = run_json([ICE, os.path.join(PUZ, "two_box.txt"), "--intended", "LR" * 3 + OPT_TWO_BOX])
        self.assertEqual(code, 1)
        self.assertTrue(any("shortcut" in f for f in r["levels"][0]["fails"]))
        code, r = run_json([ICE, os.path.join(PUZ, "two_box.txt"), "--intended", "LR" + OPT_TWO_BOX])
        self.assertEqual(code, 0)
        self.assertTrue(any("shorter solution" in w for w in r["levels"][0]["warns"]))

    def test_set_order_warning(self):
        code, r = run_json([ICE, os.path.join(PUZ, "two_box.txt"), os.path.join(PUZ, "ice_box_slide.txt")])
        self.assertEqual(code, 0)
        self.assertTrue(r["set_warnings"])

    def test_cap_unknown(self):
        code, r = run_json([ICE, os.path.join(PUZ, "two_box.txt"), "--max-states", "50"])
        self.assertEqual(code, 3)
        self.assertEqual(r["result"], "UNKNOWN")

    def test_bad_rules(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "bad.py")
            with open(p, "w") as f:
                f.write("def is_win(s):\n    return False\n")
            code, out, err = run([p, os.path.join(PUZ, "two_box.txt")])
            self.assertEqual(code, 2)
            self.assertIn("step", err)

    def test_fenced_level_and_custom_moves(self):
        with tempfile.TemporaryDirectory() as d:
            rules = os.path.join(d, "counter.py")
            with open(rules, "w") as f:
                f.write("MOVES = ['inc', 'double']\n"
                        "def parse(lines):\n    return int(lines[0])\n"
                        "def step(s, m):\n    n = s + 1 if m == 'inc' else s * 2\n    return n if n <= 40 else None\n"
                        "def is_win(s):\n    return s == 20\n")
            lv = os.path.join(d, "lv.md")
            with open(lv, "w") as f:
                f.write("Start value:\n```\n3\n```\n")
            code, r = run_json([rules, lv, "--intended", "inc,inc,double,double"])
            self.assertEqual(code, 0, r)
            self.assertEqual(r["levels"][0]["optimal"], 4)


WALK = """MOVES = "UDLR"
D = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
S = {}
def parse(lines):
    for r, row in enumerate(lines):
        for c, ch in enumerate(row):
            if ch == "@": p = (c, r)
    S["g"] = tuple(lines)
    return (p, frozenset([p]))           # remembers its path: the state space explodes
def step(s, m):
    (x, y), seen = s
    n = (x + D[m][0], y + D[m][1])
    if S["g"][n[1]][n[0]] == "#" or n in seen: return None
    return (n, seen | {n})
def is_win(s): return S["g"][s[0][1]][s[0][0]] == "G"
def event(a, m, b): return "bridge" if S["g"][b[0][1]][b[0][0]] == "b" else None
"""
OPEN = "########\n#@-----#\n#------#\n#------#\n#------#\n#-----G#\n########\n"
BRIDGE = "#######\n#@-b-G#\n#######\n"
SEARCH = os.path.join(SCRIPTS, "rule_search.py")


class PathMemoryAndEvents(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def f(self, name, text):
        p = os.path.join(self.tmp.name, name)
        with open(p, "w") as fh:
            fh.write(text)
        return p

    def test_cap_after_solution_is_a_pass_with_the_true_optimum(self):
        for extra in (["--max-states", "3000"], ["--quick"]):
            code, d = run_json([self.f("w.py", WALK), self.f("o.txt", OPEN)] + extra)
            r = d["levels"][0]
            self.assertEqual((code, d["result"], r["optimal"]), (0, "PASS", 9), extra)
            self.assertIsNone(r["dead_fraction"])
            self.assertTrue(r["notes"])

    def test_explorer_rate_survives_the_cap_and_place_makes_it_honest(self):
        o = self.f("o.txt", OPEN)
        plain = run_json([self.f("w.py", WALK), o, "--quick"])[1]["levels"][0]["explorer_solve_rate"]
        free = WALK.replace(' or n in seen: return None', ': return None')
        blind = run_json([self.f("f.py", free), o, "--quick"])[1]["levels"][0]["explorer_solve_rate"]
        placed = run_json([self.f("p.py", free + "def place(s): return s[0]\n"), o, "--quick"])[1]["levels"][0]
        self.assertIsNotNone(plain)
        self.assertGreater(placed["explorer_solve_rate"], blind)

    def test_cap_before_solution_is_still_unknown(self):
        code, d = run_json([self.f("w.py", WALK), self.f("o.txt", OPEN), "--max-states", "20"])
        self.assertEqual((code, d["result"]), (3, "UNKNOWN"))

    def test_key_event_leak(self):
        w, a, b = self.f("w.py", WALK), self.f("a.txt", BRIDGE), self.f("b.txt", BRIDGE)
        code, d = run_json([w, a, b, "--key-event", "bridge"])
        self.assertTrue(any("leak" in x for x in d["set_warnings"]), d["set_warnings"])
        code, d = run_json([w, a, self.f("o.txt", "####\n#@G#\n####\n"), "--key-event", "bridge"])
        self.assertTrue(any("won without it" in x for x in d["set_warnings"]), d["set_warnings"])

    def test_search_finds_levels_that_pass_the_solver(self):
        t = self.f("t.txt", "#######\n#@-???#\n#????G#\n#######\n")
        out = os.path.join(self.tmp.name, "out")
        p = subprocess.run([sys.executable, "-I", SEARCH, self.f("w.py", WALK), t, "--fill", "-=3,#=2,b=1", "--needs",
                            "bridge", "--min-moves", "4", "--tries", "400", "--out", out, "--json"],
                           capture_output=True, text=True, timeout=60)
        self.assertEqual(p.returncode, 0, p.stderr)
        best = json.loads(p.stdout)["candidates"][0]
        self.assertIn("bridge", best["events"])
        code, d = run_json([self.f("w.py", WALK), os.path.join(out, "cand1.txt"), "--quick"])
        self.assertEqual((code, d["levels"][0]["optimal"]), (0, best["moves"]))

    def test_piece_test_tells_needed_from_useless(self):
        lv = self.f("p.txt", "#######\n#@b-G-#\n#-##--#\n#----b#\n#######\n")
        d = run_json([self.f("w.py", WALK), lv, "--pieces", "b"])[1]["levels"][0]
        self.assertEqual([p["at"] for p in d["pieces"]], [[2, 1], [5, 3]])
        self.assertEqual(sum("does nothing" in w for w in d["warns"]),
                         sum(p["without_it"] == "nothing changes" for p in d["pieces"]))
        rules = self.f("k.py", "def parse(l): return ''.join(l)\n"
                               "def step(s, m): return s.replace('k', 'G!') if m == 'U' else None\n"
                               "def is_win(s): return '!' in s\n")
        d = run_json([rules, self.f("k.txt", "k-q"), "--pieces", "kq"])[1]["levels"][0]
        self.assertEqual([p["without_it"] for p in d["pieces"]], ["unsolvable", "nothing changes"])
        self.assertTrue(any("'q' at (2,0) does nothing" in w for w in d["warns"]), d["warns"])

    def test_search_uses_the_rules_own_score(self):
        t = self.f("t.txt", "#######\n#@-???#\n#????G#\n#######\n")
        w = self.f("w.py", WALK + "def score(lines, states, info):\n    return None if lines[1][3] != 'b' else 5\n")
        p = subprocess.run([sys.executable, "-I", SEARCH, w, t, "--fill", "-=3,#=2,b=1", "--min-moves", "4", "--tries",
                            "400", "--json"], capture_output=True, text=True, timeout=60)
        c = json.loads(p.stdout)["candidates"]
        self.assertTrue(c, p.stderr)
        self.assertTrue(all(x["level"][1][3] == "b" and x["score"] > 3 for x in c))

    def test_search_bad_input(self):
        p = subprocess.run([sys.executable, "-I", SEARCH, self.f("w.py", WALK), self.f("o.txt", OPEN), "--fill", "-=1"],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()
