"""Tests for puzzle_repair.py. Run from the skill root:
python3 -I -m unittest discover -s scripts/tests -p 'test_puzzle_repair.py'
"""
import json
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "puzzle_repair.py")
FIX = os.path.join(HERE, "fixtures", "puzzle")
INTENDED = "drdrrruLdllulullddrRRRRuLLdllluurrDullddrRR"


def run(args):
    p = subprocess.run([sys.executable, "-I", SCRIPT] + args + ["--json"], capture_output=True,
                       text=True, timeout=300)
    return p.returncode, json.loads(p.stdout) if p.stdout.strip().startswith("{") else p.stderr


class PuzzleRepairTests(unittest.TestCase):
    def test_unsolvable_gets_two_edit_fix(self):
        code, r = run([os.path.join(FIX, "repair_blocked.txt")])
        self.assertEqual(code, 0)
        self.assertEqual(r["original"]["result"], "unsolvable")
        best = r["fixes"][0]
        self.assertEqual(len(best["edits"]), 2)
        self.assertEqual(best["pushes"], 9)

    def test_shortcut_closed_with_one_wall(self):
        code, r = run([os.path.join(FIX, "repair_shortcut.txt"), "--intended", INTENDED])
        self.assertEqual(code, 0)
        best = r["fixes"][0]
        self.assertEqual(len(best["edits"]), 1)
        self.assertEqual(best["edits"][0]["to"], "#")
        self.assertEqual(best["moves"], len(INTENDED))

    def test_nothing_to_fix(self):
        code, r = run([os.path.join(FIX, "two_box.txt")])
        self.assertEqual(code, 0)
        self.assertIn("nothing to fix", r["note"])

    def test_no_fix_found(self):
        code, r = run([os.path.join(FIX, "unsolvable_corner.txt"), "--depth", "1"])
        self.assertEqual(code, 1)
        self.assertEqual(r["fixes"], [])


if __name__ == "__main__":
    unittest.main()
