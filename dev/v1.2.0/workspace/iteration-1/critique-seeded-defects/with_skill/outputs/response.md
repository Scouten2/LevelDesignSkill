I checked everything before writing this: each puzzle went through a Sokoban solver, and the platformer level went through a reachability checker using the numbers in player_kit.json. Two levels can't be finished at all, and one design-notes item is a seizure risk. Fix those three before Friday. After that, the boss key and the Puzzle 3 shortcut are the next most important.

Coordinates are (column, row), counted from 0 at the top-left of each file.

---

## Must fix before Friday

### 1. Platformer 1-3 can't be finished: the pit is wider than the player can jump
- **Evidence:** The pit runs from column 14 to column 19 (rows 5–6), so it's 6 tiles wide. A running jump covers 5 tiles. Even with coyote time, the checker says the goal can't be reached: the player gets no further than column 13. Nothing in the map is out of range except this pit.
- **Player impact:** Every tester gets stuck at the first pit. This is also the worst kind of impossible jump. At 120% of the jump distance it looks like it should be makeable, so testers will keep dying on it and decide the controls are bad instead of deciding the jump can't be done.
- **Fix:** Extend the left edge so the pit is 3 tiles wide (columns 17–19). That's 60% of the jump distance, which is a normal size for a pit on the main route of an early level like 1-3. Change rows 5 and 6:
  ```
  before: XXXXXXXXXXXXXX------XXXXXX^^^XXXXXXX
  after:  XXXXXXXXXXXXXXXXX---XXXXXX^^^XXXXXXX
  ```
  Checked by the reachability checker: the goal can be reached; the hardest jump is the spike hop up to (29,3) at 58% of the player's range; both coins can be reached; there are no softlocks. If you want this pit to be a real skill test, 4 tiles also passes (71%), but don't go to 5: that leaves no room for error, and there's no checkpoint before it.
- **Cost:** cheap (6 tiles).

### 2. Puzzle 2 can't be solved: the player is stuck from the first move
- **Evidence:** The player starts in a dead-end corridor at (5,3). The only move is left to (4,3), and the only push from there shoves the box at (3,3) into the box at (2,3), which isn't allowed. The solver agrees: no solution, and the search stops after one position. Testers can't move either box.
- **Player impact:** It's broken from the first second, and it sits right before your finale.
- **Fix:** Open two wall tiles so the player can walk around the pair. That gives the player access to both boxes:
  ```
  before      after
  #######     #######
  #.--###     #.--###
  #-#-###     #-#--##   (4,2) opened
  #-$$-@#     #-$$-@#
  #-#-###     #---###   (2,4) opened
  #.--###     #.--###
  #######     #######
  ```
  Checked by solver: solvable in 9 pushes / 33 moves, with a single solution (counting different orders of the same pushes as one). The player has to switch between the boxes twice and make one push that moves a box away from its goal, so "which one first" really matters.
  One caveat: neither possible first push loses on its own, so the ordering decision happens a little later in the solve. If you want the very first push to be the trap, a different two-tile change does that: open (4,1) and (3,5) instead (7 pushes / 31 moves, 1 of 2 first pushes is a trap). It's easier overall, though.
- **Cost:** cheap.

### 3. The finale's lightning is a photosensitive-seizure risk
- **Evidence:** The design notes say the screen flashes white 6 times per second for about 4 seconds. The accessibility standards for flashing (WCAG and Xbox's guidelines; the Harding test checks against them) fail anything above 3 flashes per second, and a full-screen white flash is the most dangerous kind. A warning screen isn't an accepted fix; the guidance is to remove the content.
- **Player impact:** It's a real health risk for photosensitive players, about 1 in 4,000 people, and many of them don't know they're at risk. It's also mandatory, because the finale is on the only route.
- **Fix, best first:** (a) Make the lightning at most 3 flashes per second, as separate strikes with dark gaps between them, which also reads more like real lightning. (b) Brighten only the sky or background instead of the whole screen, and keep the brightness change small. (c) Add a "reduce flashing" option. Before release, run a capture of the finale through the Harding FPA test or an equivalent tool.
- **Cost:** cheap (timing and a curve change).

---

## Fix if you can

### 4. The key to the boss door is behind a secret that only a colour shift hints at
- **Evidence:** The notes say the bonus room holds the key needed for the final boss door, and the only cue is a brick that is "slightly redder" than the others.
- **Player impact:** A secret that the main route needs isn't optional anymore. It's a wall that only the players who happen to notice get past. Most first-time players will reach the boss door without the key, and they'll have nowhere to look. A subtle red shift is also close to invisible for players with red-green colour blindness (roughly 1 in 12 men), so for them the level can't be finished. The usual rule is to put at least two separate cues on every decision on the main route, and never to rely on colour alone.
- **Fix, cheapest first:**
  - **Move the key and keep the secret.** Put the key on the main route. The bonus room then gives an optional reward (coins, a life, a cosmetic), and the subtle red brick is fine for that. This is what I'd do.
  - **Keep the key there and make the door findable.** Give the brick a shape cue (a crack, a different outline, a missing mortar line) as well as the colour. Add a second cue such as a coin trail leading to it, a hollow sound when hit, or particles. Then let the player see the locked boss door, or the key, before they have to search, so they know what they're looking for.
  - Whichever you choose, the room isn't in platformer_1-3.txt yet, so I couldn't check that it can be reached or that the player can get back out. Once it's in the map, I can run it through the checker.
- **Cost:** cheap (move the key) to medium (new cues).

### 5. Puzzle 3, the "hardest" finale, has a shortcut and is currently the easiest real puzzle
- **Evidence:** Your intended 43-move solution works, but the solver finds a 23-move solution that needs only 4 pushes: push the bottom box right twice onto (5,6), then the right box right and down onto (7,6). Your intended solution takes 10 pushes. The shortcut is also the obvious first idea, with no counter-intuitive pushes.
- **Player impact:** Testers will solve the finale with the first thing they try, in fewer pushes than the tutorial-plus-one before it. The puzzle wing ends on its least interesting room.
- **Fix:** Add one wall at (7,3). That cuts the player off from (7,4), the only tile a push down onto goal (7,6) can come from:
  ```
  before        after
  #########     #########
  #----#-##     #----#-##
  #--#----#     #--#----#
  #----#--#     #----#-##   (7,3) walled
  #--@###-#     #--@###-#
  #-#---$-#     #-#---$-#
  #--$-.-.#     #--$-.-.#
  #########     #########
  ```
  Checked by solver: your exact 43-move solution is now the shortest (10 pushes), and it's the only solution (ignoring order). It now has 3 counter-intuitive pushes, and the obvious first push (the right box to the right) is now a dead end. That's a good thing in a finale: the player tries the shortcut, sees why it fails, and finds the real answer. With this fix the difficulty goes up across the three rooms (2 → 9 → 10 pushes; 0 → 1 → 3 counter-intuitive pushes). Those counts are only approximate guides to difficulty, so confirm the order in the playtest.
  Optional: the top-left room (columns 1–4, rows 1–3) isn't used by the solution. You could trim it to make the board easier to read, or leave it as room to make mistakes in.
- **Cost:** cheap (1 tile).

---

## Smaller notes

- **Storeroom dead end (1-3):** a dead end with nothing in it costs testers time and teaches them that exploring doesn't pay off. Put something small in it (a coin, a bit of story set dressing, a glimpse of the boss door), or cut it. Also, the storeroom isn't in the map file: the start is at column 1, so there's no room to its left. Make sure the build matches the file you test with.
- **Puzzle 1 can be lost:** 2 of the 4 possible first pushes (box up or down into the wall) leave it unsolvable. That isn't terrible in a tutorial if restart is one obvious button. If you want it impossible to fail, make rows 1 and 3 solid wall so the room is a single corridor: the only push is towards the goal (checked: solvable in 2 pushes, no dead ends). Either way, make sure testers know about undo and restart before Puzzle 2, which needs them.
- **No checkpoints in 1-3:** fine for the map as it stands. It's 36 tiles wide, so a death costs only a few seconds. Revisit this if the secret room, the boss door or anything else makes the real level longer.

## What's working (keep it)
- Puzzle 1 is a clean introduction: the solution is two pushes in a straight line with nothing else to think about.
- Your intended Puzzle 3 solution is a good one: it makes the player switch between the boxes and make counter-intuitive pushes, so it deserves to be the only way through.
- Apart from the pit, 1-3's jumps are well judged. The spike hop and the step up to the flag sit comfortably within the player's range, and the coins on the start floor pull the player right.

## What to watch on Friday
1. **Puzzle 2:** do most testers solve it, and do they say something like "I had to move that one first"? If they solve it by trial and error without noticing the order, switch to the alternative fix with the trap first push.
2. **Puzzle 3:** do testers try the right box first, undo, and then find the real solution? That "aha" moment is what the fix is for. Time each room: Puzzle 3's median time should be the longest of the three.
3. **1-3 pit:** count deaths at the pit. More than about one death per tester on a 3-tile pit points to a feel problem (acceleration, jump buffering), not to the pit size.
4. **Boss key** (if you keep the secret version): how many testers find the room without help, and how long they search. Don't help them; where they get stuck is the result.

---

<details><summary>How this was checked</summary>

- Format check of all grids: no errors (rectangular, one start, as many boxes as goals, closed walls).
- Puzzle 1: solvable, 2 pushes (`RR`); 2 of 4 first pushes are traps.
- Puzzle 2: no solution (search stopped after 1 position). Fixed version: 9 pushes / 33 moves, one solution, 1 counter-intuitive push, 0 first-push traps.
- Puzzle 3: your solution works (43 moves / 10 pushes), but a shorter one exists: 4 pushes / 23 moves (`llddrRRurRllluururrdrdD`). With (7,3) walled: your solution is the shortest, one solution, 3 counter-intuitive pushes, 1 of 4 first pushes is a trap.
- Platformer 1-3 (jump height 3, jump distance 5, player 1x2, air control, 0.1 s coyote time): goal not reachable, player gets no further than column 13. With a 3-tile pit: goal reachable, hardest jump 58% of the player's range, both coins reachable, no softlocks.
- Not checked: the timing of the lightning, the secret door, the bonus room, the boss door and the storeroom (none of them are in the map file), and moment-to-moment game feel. Those last ones are for the playtest.

To re-run from the skill folder: `python3 -I scripts/grid_puzzle_solve.py puzzle3.txt --metrics --intended <solution>` and `python3 -I scripts/platformer_reach.py platformer_1-3.txt --kit player_kit.json`.
</details>
