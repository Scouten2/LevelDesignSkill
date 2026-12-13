#!/bin/bash
S=/home/user/LevelDesignSkill/level-design-workspace/skill-new
f=$1; shift
python3 -I $S/scripts/grid_lint.py $f --legend puzzle --expect @=1 --closed | head -2
python3 -I $S/scripts/grid_puzzle_solve.py $f --metrics --classes "$@" | grep -v "^Not modelled"
echo "--- no ice:"
python3 -I $S/scripts/grid_puzzle_solve.py $f --forbid ice | grep -E "SOLV|pushes|solution"
