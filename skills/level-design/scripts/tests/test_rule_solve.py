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


if __name__ == "__main__":
    unittest.main()
