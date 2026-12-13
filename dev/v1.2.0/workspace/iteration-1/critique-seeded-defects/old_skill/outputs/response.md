Short version: don't send this build on Friday yet. Three things would wreck the session. The lightning strobe is a seizure risk to your testers, nobody can finish platformer 1-3, and puzzle 2 can't be solved from its starting position. All three are cheap to fix, and I've put verified fixes below. After those come a key hidden behind a secret, a "hardest" puzzle that's really the easiest, and an empty dead end.

I ran every grid through a solver and a reachability checker using your `player_kit.json`, and I re-ran each fix below the same way.

---

## Must fix before Friday

### 1. The finale lightning flashes at twice the safe limit
- **Evidence:** design_notes.md says the screen flashes white 6 times per second for about 4 seconds. The usual photosensitivity limit (WCAG / Xbox XAG 118, which the Harding test is built on) is **no more than 3 flashes in any one second** when a flash covers more than about 20–25% of the screen. A full-screen white flash is far over that area, and 4 seconds is a sustained run.
- **Player impact:** this can trigger seizures in players with photosensitive epilepsy, and some people don't know they have it until it happens. You'd be exposing real playtesters to it. It also fails platform certification.
- **Fix (any one works; the first two together are best):**
  - Slow it to 3 flashes per second or fewer, with irregular gaps (e.g. 2 strikes, a pause, 1 strike).
  - Make each flash a brightness change of less than 10%, or limit it to a small part of the screen (the sky band, not the whole view). Sell the storm with thunder, rain and silhouettes instead.
  - Avoid saturated red in any flash.
  - Add a "reduce flashing" option, and run the sequence through the Harding FPA test (or an equivalent) before release.
- **Cost:** cheap (tweak the effect's timing and intensity).

### 2. Platformer 1-3 can't be finished: the first pit is 6 tiles wide and the jump only covers 5
- **Evidence:** the gap runs from columns 14 to 19 on rows 5–6, which is **6 empty tiles**. Your kit's running jump is 5 tiles. The reachability check says the goal is **not reachable**. The player can't get past column 13, and the flag at (32,2) is never reached. Everything after the gap is fine once you can cross it.
- **Player impact:** every tester dies at the first pit, over and over, and the session ends there. Because 6 tiles is only just beyond 5, it also *looks* makeable, so players will blame themselves or the controls instead of the level.
- **Fix:** extend the left ground by 2 tiles (columns 14–15 solid), which makes the gap 4 tiles, 71% of the jump. A first pit should sit comfortably inside the kit. The pit and the spike jump both pass the check with this change:

```
   0         1         2         3
   012345678901234567890123456789012345
00|------------------------------------
01|------------------------------------
02|--------------------------------F---
03|------------------------------XXXXXX
04|-@--------o-o----------------XXXXXXX
05|XXXXXXXXXXXXXXXX----XXXXXX^^^XXXXXXX
06|XXXXXXXXXXXXXXXX----XXXXXXXXXXXXXXXX
```
  Change: rows 5–6, columns 14–15, `-` → `X`. Checked by script: goal reachable, hardest required jump uses 71% of the kit, both coins reachable, no softlock pits.
  - Optional extra: the coins at (10,4) and (12,4) sit on flat ground doing nothing. Move them into a small arc over the pit so they show the jump's shape and reward taking it.
- **Cost:** cheap (two columns of tiles).

### 3. Puzzle 2 ("the pair") can't be solved: the player is locked out from the first move
- **Evidence:** the solver says **unsolvable**, and it found only 1 state to explore. The player starts at (5,3), and the only way forward is pushing the box at (3,3) into the box at (2,3), which isn't allowed. The player can't reach the loop on the left at all, so the "which box first?" choice never comes up.
- **Player impact:** testers are stuck on screen one of the puzzle and will report a bug, not a puzzle.
- **Fix:** open two wall tiles, (4,2) and (2,4). This keeps your concept and makes it real:

```
   0123456
00|#######
01|#.--###
02|#-#--##   <- (4,2) opened
03|#-$$-@#
04|#---###   <- (2,4) opened
05|#.--###
06|#######
```
  Checked by script: solvable in 9 pushes / 33 moves, and there is only one solution. The solution has one counter-intuitive push: you must first push the *right-hand* box down out of the way, which frees the left box. That's exactly the "which one first?" aha you described.
- **Cost:** cheap.

---

## Fix before or soon after Friday

### 4. The boss key is behind a secret with only one subtle cue
- **Evidence:** the bonus room is reachable only through a door marked by "a slightly redder brick, no other cue", but it holds the key for the final boss door. A secret that gates the critical path isn't a secret; it's a hidden wall in front of the ending. (The bonus room isn't in platformer_1-3.txt, so I couldn't check it with a script; this comes from your notes.)
- **Player impact:** most players won't spot a slightly redder brick, especially players with colour-vision deficiency. Anyone who misses it walks the whole game to the boss door and can't open it. Then they have to backtrack with no idea where to look. Expect that to be the main complaint from Friday.
- **Fix (pick one):**
  - **Best:** put the boss key on the main path, and keep the bonus room a true optional secret with an optional reward (coins, a cosmetic, a shortcut).
  - Keep the key there but make the door findable. Add at least two independent cues that don't rely on colour alone: a crack or shape difference, a coin trail leading to it, a sound, a visible glimpse of the room. Also add a hint at the boss door ("the key lies in level 1-3").
- **Cost:** cheap (move the key) to medium (extra cues and a hint).

### 5. Puzzle 3, the "hardest" finale, has a shortcut and is really the easiest real puzzle in the wing
- **Evidence:** your 43-move solution is valid, but the solver finds a much shorter one: **4 pushes / 23 moves** instead of your 10 pushes / 43 moves. The shortcut is `llddrRRurRllluururrdrdD`: push the bottom box right twice onto (5,6), then walk around and push the other box right and down onto (7,6). It needs no counter-intuitive pushes and only one switch between boxes.
- **Player impact:** testers solve the finale in about 20 seconds and never see the clever part. The wing ends on its flattest note.
- **Fix:** wall off one tile, (4,2). Your intended solution then becomes the only way to win:

```
   012345678
00|#########
01|#----#-##
02|#--##---#   <- (4,2) is now a wall
03|#----#--#
04|#--@###-#
05|#-#---$-#
06|#--$-.-.#
07|#########
```
  Checked by script: your exact 43-move solution is now optimal (10 pushes, no shorter solution, only one solution). It has 3 counter-intuitive pushes, versus 1 in the fixed puzzle 2 and 0 in puzzle 1, so the wing now ramps up: puzzle 1 takes 2 pushes, puzzle 2 takes 9, puzzle 3 takes 10 with the most backtracking. Those difficulty numbers come from the solver and only rank the puzzles against each other. Testers will tell you whether the jump from 2 to 3 feels big enough.
- **Cost:** cheap (one tile).

---

## Smaller notes

6. **Empty storeroom left of the start:** a dead end with nothing in it teaches players that exploring doesn't pay, right at the start of the level. It also can't be just atmosphere yet, because the map shows only one empty column there. Either give it a small payoff (a coin, a story prop, the first hint about the red-brick tell from #4) or cut it. Cheap.
7. **No checkpoint in 1-3:** I agree, at about 36 tiles a death costs only a few seconds, so you don't need one. Re-check this if the bonus room or the storm section makes the level longer.
8. **Puzzle 1 tutorial:** solvable in 2 pushes, fine. Two of the four possible first pushes (box up or down against the wall) make it unsolvable. That's an OK way to learn "walls trap boxes", as long as restart is one button press and it's obvious. Testers should never need a menu to restart.

## What's working (keep it)
- Puzzle 2's concept: once it's open, the "free the near box by moving the far one" moment is a good second-room idea.
- Puzzle 3's intended solution is genuinely the interesting route; the fix only stops players bypassing it.
- 1-3 after the pit: the spike jump onto the stairs to the flag is a sensible jump (58% of the kit), with a step up that previews the climb to the flag.

## Things to watch for on Friday
- **Puzzle 2:** do testers try the left box first and get stuck? Count resets. If most need 3 or more, add a hint (e.g. a scuff mark in the lower pocket).
- **Puzzle 3:** time to solve compared with puzzle 2. If it isn't clearly longer, the finale still needs more depth.
- **1-3 pit:** deaths at the first pit should be at most one per tester.
- **Secret door (if you keep it gating the key):** count how many testers find it without help. If it's under about half, move the key.

---

<details><summary>How this was checked</summary>

- Puzzles: format and closed-room lint pass on all three. The solver results were puzzle 1 solvable (2 pushes), puzzle 2 **unsolvable**, puzzle 3 solvable at 4 pushes / 23 moves, with your intended solution flagged as a shortcut case. After the fixes, puzzle 2 is solvable at 9 pushes / 33 moves with 1 solution, and puzzle 3 is solvable at 10 pushes / 43 moves with your solution optimal and 1 solution.
- Platformer: the reachability check with your kit (jump height 3, distance 5, player 1x2, air control) failed on the original, with the furthest column reached being 13. The fixed map passed, with a hardest jump of 71%, both coins reachable and no softlocks.
- Not modelled: the camera, the secret room (not in the file), the storm effect itself (it needs a Harding-style test on captured footage), and how readable the tiles look.

To re-run the checks yourself, from the level-design skill folder:
```
python3 -I scripts/grid_puzzle_solve.py puzzle3.txt --metrics --classes --intended drdrrruLdllulullddrRRRRuLLdllluurrDullddrRR
python3 -I scripts/platformer_reach.py platformer_1-3.txt --kit player_kit.json
```
</details>
