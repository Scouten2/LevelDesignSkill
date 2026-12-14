**Verdict: not ready for Friday yet.** There is one safety problem, two levels that can't be finished as intended (puzzle 2 has no solution, and level 1-3 can't be completed), and one finale that is easier than its own tutorial. Every fix below is cheap, mostly a wall tile or a single number, and I've checked each fixed version with a solver or reach checker.

Coordinates are (col,row), counted from 0 at the top-left.

---

### 1. The lightning storm can trigger seizures (safety: fix before anyone plays)
- **Evidence:** the design notes say the screen flashes white 6 times per second for about 4 seconds. The common photosensitivity limit (WCAG, Xbox Accessibility Guideline 118) is no more than 3 flashes in any one second over about 20% or more of the screen. A full-screen white flash at 6 Hz is double that limit, and 4 seconds is long enough to matter. A splash-screen warning does not fix this: the guidance is to remove the content.
- **Player impact:** about 1 in 4,000 people have photosensitive epilepsy, and many more find this kind of flashing uncomfortable. You can't screen for it with a handful of playtesters, so the risk falls on whoever happens to be in the room.
- **Fix (any one is enough):** use 1–2 strikes per second at most, with the bolt itself flashing rather than the whole screen. Or keep the rhythm but limit the brightness change to under 10%, for example a dim blue-grey wash instead of white. Or flash only a small area of the sky. Avoid saturated red. Before ship, run the capture through the Harding FPA test or an equivalent tool. A "reduce flashing" toggle is a good extra, but it doesn't replace fixing the default.
- **Cost:** cheap (tuning values).

### 2. Puzzle 2 ("the pair") has no solution
- **Evidence:** the solver reports UNSOLVABLE. The player starts at (5,3) and can only reach (4,3). The only push available sends box (3,3) left into box (2,3), which is blocked. The level is stuck on the first move.
- **Player impact:** every tester gets stuck here and either quits or needs rescuing, so you lose the rest of the session's data on the puzzle wing.
- **Fix:** no single wall change fixes it. Opening two walls does, and this is my pick. Open **(4,1)** and **(4,2)**:
  ```
     0123456
  00|#######
  01|#.---##
  02|#-#--##
  03|#-$$-@#
  04|#-#-###
  05|#.--###
  06|#######
  ```
  Checked by solver: solvable in 7 pushes / 33 moves, with only one solution. That solution needs the boxes interleaved: the left box moves first, then the right box goes up and around, then the left box finishes. So "which one first" really matters. Alternatives that also check out: open (2,2)+(4,2), which is easier (7 pushes / 25 moves, two solutions), or open (2,2)+(4,4), which is harder (9 pushes, one counter-intuitive push). The harder option would crowd your finale.
- **Cost:** cheap.
- One caveat: in every fixed version, no *first* push is a trap. Players won't feel punished for picking the wrong box first, they'll just find it doesn't work. Treat that as a playtest question (see the end).

### 3. Level 1-3 can't be completed: the pit is wider than the player can jump
- **Evidence:** the reach checker, using your kit, reports goal NOT REACHABLE and gets no further than column 13. The pit at cols 14–19 is 6 tiles wide, and the running jump is 5 tiles. That puts it at 120% of the jump, which is the worst range: it *looks* makeable, so players will keep trying and dying.
- **Player impact:** 100% of testers are stopped at the first gap, and they'll blame themselves for missing a jump that can't be made.
- **Fix:** narrow the pit to **4 tiles** by filling cols 18–19 with ground:
  ```
     0         1         2         3
     012345678901234567890123456789012345
  00|------------------------------------
  01|------------------------------------
  02|--------------------------------F---
  03|------------------------------XXXXXX
  04|-@--------o-o----------------XXXXXXX
  05|XXXXXXXXXXXXXX----XXXXXXXX^^^XXXXXXX
  06|XXXXXXXXXXXXXX----XXXXXXXXXXXXXXXXXX
  ```
  Checked by reach script: goal reachable, and the hardest jump uses 71% of the player's jump. Nothing is above the 90% "too tight for the main path" line, and both coins can be reached. A 5-tile pit also passes, but at 89%, right on the edge of what's reasonable for a first-world level. I'd keep that size for an optional route.
- **Cheap extra:** move the two coins at (10,4) and (12,4) into an arc over the pit. That gives players a second cue for "jump here, you can make it".
- **Cost:** cheap.

### 4. The secret room holds a required key, and the only clue is a colour
- **Evidence:** the notes say the bonus room holds the key to the final boss door, and the only way to find it is a brick that's "slightly redder". That makes a required item depend on one cue that players with red-weak colour vision can't see, and that many other players will miss. Something can be a real secret or required for progress, but not both. (The secret door and bonus room aren't in platformer_1-3.txt, so I couldn't check their placement.)
- **Player impact:** most first-time players won't find it, so they reach the boss door with no key, and the game is softlocked unless they backtrack and search every brick.
- **Fix (pick one):**
  - **(a) Cheapest:** move the boss key onto the main path and let the bonus room keep a reward that's nice but optional, like coins, a collectible or a view. Then subtle is fine.
  - **(b) Keep the key there, but make the door findable:** use at least two cues that don't rely on colour. For example, a cracked or offset brick shape, a hollow sound when hit, a coin trail leading to it, and a draught or particles. Also make the boss door visible *before* the secret, so players know they need something.
  - **(c) Teach the tell:** see #6.
- **Cost:** cheap (a) / medium (b).

### 5. Puzzle 3 (the finale) has a shortcut and is easier than the puzzle before it
- **Evidence:** your 43-move solution is legal, but the solver finds one in **4 pushes / 23 moves**, against 10 pushes in your solution. Players push the left box right twice onto (5,6) and the right box right once to (7,5). Then they walk round the top through (6,2)→(7,2)→(7,3)→(7,4) and push it down onto (7,6). That's 0 counter-intuitive pushes. As the level stands, the finale needs less thinking than the fixed puzzle 2.
- **Player impact:** most players will stumble onto the short route, and the wing ends on an anticlimax.
- **Fix:** add a wall at **(7,3)** to close the route round the top:
  ```
     012345678
  00|#########
  01|#----#-##
  02|#--#----#
  03|#----#-##
  04|#--@###-#
  05|#-#---$-#
  06|#--$-.-.#
  07|#########
  ```
  Checked by solver: your 43-move solution is now optimal and the only solution, with 10 pushes and 3 counter-intuitive pushes (the right box has to go *away* from its goal, left and down, first). Pushing that box right as the first move is a trap. The difficulty order is now right: puzzle 1 has 2 pushes, puzzle 2 has 7, and puzzle 3 has 10 with 3 counter-intuitive pushes. A wall at (4,2), (5,2) or (6,2) works too, but (7,3) leaves the fewest dead-end states, so players will need undo less often.
- **Cost:** cheap.

---

### Secondary notes
6. **Empty storeroom left of the start.** It isn't in the map: the start is at (1,4) and only col 0 is to its left. A dead end with nothing in it teaches players that exploring doesn't pay, and that's the opposite of what your secret room needs. Either cut it or, better, have it teach the secret: put a cracked, odd-coloured brick there that hides a coin. Players learn the tell somewhere safe, and the real secret becomes fair. Cheap.
7. **Puzzle 1 tutorial has traps.** 2 of the 4 possible first pushes (box up or down) make the puzzle unwinnable. That's fine if restart is one button and you *want* to teach it. If not, wall off (3,1) and (3,3) and the room can't be failed (checked: 2 pushes, no traps). Cheap.
8. **No checkpoints.** That's reasonable for a level about 35 tiles long, as long as the bonus-room detour isn't included. If the key stays in the secret room (#4b), a death on the spikes at (26–28,5) sends players back past the secret, so add a checkpoint at the landing after the pit, around (20,4).
9. **Spikes as the first spike encounter.** If 1-3 is where spikes first appear, give players 1 second of warning on screen before they have to commit. The landing strip at cols 18–25 after the pit fix helps.

### What works
- Puzzle 1 does one thing clearly: 2 pushes, one solution.
- Puzzle 2 is a good idea, and once it has room to move, the fix really does make order matter.
- Your puzzle 3 solution is a nice puzzle once the shortcut is closed. Making the right box go backwards first is a real insight.
- Level 1-3 has a clean shape: run, gap, rest strip, spikes, step-up to the flag.

### What to watch on Friday
- **Puzzle 2:** I predict at least half of testers try the right box first and then switch. If most players solve it without hesitating, the "which first" idea isn't landing.
- **Puzzle 3:** I predict most testers try pushing the right box towards its goal first and have to undo. Time from entry to solve should be longer than puzzle 2. If it isn't, it isn't reading as the finale.
- **Level 1-3 pit:** expect at most 1 death per tester on average. More than that means the gap or the coin cue needs work.
- **Secret door (if you keep option b):** log how many testers find it without help. If fewer than about 70% find it and the key is still required, go with option (a).
- Don't help testers. Note where they stop and what they try.

---

**Appendix: how this was checked**
I ran the level-design skill's Python checkers (they're not in your folder; run each from the skill's directory with `python3 -I scripts/<name>.py`): `grid_lint.py` on all four maps (all pass the format checks), `grid_puzzle_solve.py --metrics --classes` on each puzzle and fix (`--intended` for puzzle 3), `puzzle_repair.py` to find the wall fixes, and `platformer_reach.py --kit player_kit.json` on the original and fixed 1-3. The checkers don't model the camera, enemy timing, flashing, or the secret door and bonus room, which aren't in the map file. Those points are design judgement, not script results.
