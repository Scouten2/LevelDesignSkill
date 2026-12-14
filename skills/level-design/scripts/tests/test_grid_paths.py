"""Tests for grid_paths.py. Run from the skill root:
python3 -I -m unittest discover -s scripts/tests -p 'test_grid_paths.py'
"""
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "grid_paths.py")
SUBWAY = os.path.join(HERE, "fixtures", "paths", "subway.txt")


def run(args, stdin=None):
    p = subprocess.run([sys.executable, "-I", SCRIPT] + args + ["--json"], input=stdin,
                       capture_output=True, text=True, timeout=60)
    return p.returncode, (json.loads(p.stdout) if p.stdout.strip().startswith("{") else p.stderr)


class GridPathsTests(unittest.TestCase):
    def test_costs_turns_and_los(self):
        code, r = run([SUBWAY, "--points", "@HE", "--cost", "#=x,~=2", "--los-block", "#", "--move", "4"])
        self.assertEqual(code, 0)
        self.assertEqual([p["name"] for p in r["points"]], ["@1", "H1", "E1"])
        self.assertEqual(r["cost_matrix"]["H1"]["E1"], 3)
        self.assertEqual(r["turns"]["@1"]["E1"], 4)
        self.assertTrue(r["line_of_sight"]["H1-E1"])
        self.assertFalse(r["line_of_sight"]["@1-H1"])

    def test_water_cost_changes_route(self):
        _, cheap = run([SUBWAY, "--points", "@HE", "--cost", "#=x,~=1"])
        _, dear = run([SUBWAY, "--points", "@HE", "--cost", "#=x,~=9"])
        self.assertLessEqual(cheap["cost_matrix"]["@1"]["H1"], dear["cost_matrix"]["@1"]["H1"])

    def test_door_blocks_when_impassable(self):
        code, r = run([SUBWAY, "--points", "@HE", "--cost", "#=x,|=x,~=2"])
        self.assertEqual(code, 1)
        self.assertIn(["@1", "H1"], r["unreachable_pairs"])

    def test_diagonal_no_corner_cutting(self):
        grid = "#####\n#@#-#\n##-H#\n#####\n"
        code, r = run(["-", "--points", "@H", "--diagonal", "1.5"], stdin=grid)
        self.assertEqual(code, 1)  # @ is sealed: the only diagonal exit cuts a wall corner
        grid = "#####\n#@--#\n#--H#\n#####\n"
        code, r = run(["-", "--points", "@H", "--diagonal", "1.5"], stdin=grid)
        self.assertEqual(r["cost_matrix"]["@1"]["H1"], 2.5)

    def test_reach_map(self):
        code, r = run([SUBWAY, "--points", "@HE", "--cost", "#=x,~=2", "--reach", "@1:1"])
        self.assertEqual(r["reach_map"][1][:5], "#@*-#")
        self.assertEqual(r["reach_map"][2][:3], "#*-")

    def test_bad_input(self):
        code, err = run([SUBWAY, "--points", "Z"])
        self.assertEqual(code, 2)
        code, err = run([SUBWAY, "--points", "@", "--cost", "##=3"])
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main()
