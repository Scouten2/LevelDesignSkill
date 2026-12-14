# BALLAST: a zero-gravity throwing puzzle

## The mechanic

You're a salvage diver floating in a derelict ship with no gravity. **You can't walk.** The only way to move is to throw one of the ballast weights you're carrying. Every throw sends the weight one way and you the opposite way.

That makes every move a cost and a placement at the same time. Whatever you throw is gone until you crash back into it, and wherever it lands becomes a place you can stop later. Players stop thinking "where do I walk?" and start thinking "where do I leave my stuff so it catches me later?"

Not boxes plus one gimmick, because:
- You never push anything.
- The world never moves on its own.
- Your inventory is your fuel, and also the only brakes in the level.

**Closest relatives (cliché check).** Ice-sliding puzzles (Pokémon gyms and similar) share the "slide until you hit something" feel. The difference is that you can't push off walls, every move spends a resource, and the thing you spend comes to rest somewhere and changes the board. Two other ideas I dropped:
- **Light bridges you can only cross toward a lamp, because your own shadow erases them.** The only state is your position, so every level is really a maze. It could work as a secondary mechanic later.
- **Footprints that paint arrows for a rolling marble.** Too close to track-drawing games like Cosmic Express.

### Exact rules (these are what the levels were checked against)

1. **Throw (the only action):** choose a direction while holding at least 1 ballast. The tile next to you in that direction must be open floor. You can't throw into a wall or into a resting ballast.
2. **The ballast** slides in that direction until the next tile is a wall or another resting ballast, then stops there.
3. **You** slide the opposite way at the same moment:
   - You stop when the next tile is a wall.
   - If you slide onto a resting ballast, you grab it (+1 held) and stop on that tile.
4. **Bracing:** if there's a wall right behind you, the throw doesn't move you. Only the ballast flies.
   - A consequence: you can never push off a wall you're touching, because that would mean throwing into it.
   - So walls only let you slide along them, and an outside corner is a dead end.
5. **The hatch counts only if you stop on it.** Sliding over it does nothing.

**Two features the game needs:**
- **One-key undo and restart.** In these levels 57–98% of reachable states can no longer be won (solver count). That number measures how much undo matters, not how hard the level is.
- **An aiming preview.** While aiming, show both paths: a ghost of the ballast and a ghost of you. Show "BRACED" when you won't move.

### Legend (all grids)

| Glyph | Meaning |
|---|---|
| `#` | wall / pillar |
| `-` | open floor (vacuum) |
| `@` | you (start) |
| `o` | resting ballast (you grab it by sliding into it) |
| `X` | exit hatch |

- Coordinates are `(col,row)`, origin top-left, row 0 at the top.
- Solutions are written as the **direction you throw**. You travel the opposite way.

---

## Level 1: "Kickback" (7×7, holding 2)

```
   0123456
00|#######
01|##X####
02|##-####
03|##--@-#
04|##-####
05|##-####
06|#######
```
You (4,3), holding 2. Hatch (2,1).

**Solution: `R D` (2 throws)**

| # | Throw | Ballast stops at | You end at |
|---|---|---|---|
| 1 | Right | (5,3) | (2,3), stopped by the wall |
| 2 | Down | (2,5) | (2,1): the hatch, win |

**What it teaches:** you go the opposite way from your throw. The natural instinct is to throw left, "toward" the hatch column. That flings you right into the dead end at (5,3), stranded. The level is two throws long, so the mistake costs one second and the lesson sticks.

**Checked by my solver:** one solution. Of the two possible first throws, Left can't be won from.

## Level 2: "Grab" (10×6, holding 1)

```
   0123456789
00|##########
01|######X###
02|#--------#
03|#-@---o--#
04|#--------#
05|##########
```
You (2,3), holding 1. Ballast (6,3). Hatch (6,1).

**Solution: `L D` (2 throws)**

| # | Throw | Ballast stops at | You end at |
|---|---|---|---|
| 1 | Left | (1,3) | slide right, grab the ballast at (6,3) and stop |
| 2 | Down | (6,4) | (6,1): the hatch, win |

**What it teaches:** a ballast floating in the open is both a brake and fuel. Sliding into one stops you mid-room and refills your hand.
- Without it, nothing could stop you under the hatch.
- You start with only 1 throw, so grabbing it is the only way to make a second move.

**Checked by my solver:** one solution. All three other first throws (Up, Down, Right) strand you.

## Level 3: "Leave It Where You'll Land" (9×8, holding 3)

```
   012345678
00|#########
01|#####X###
02|#-------#
03|#--#----#
04|#-o---#-#
05|#-#-@---#
06|#-------#
07|#########
```
You (4,5), holding 3. Ballast (2,4). Pillars (3,3), (6,4), (2,5). Hatch (5,1).

**Solution: `R D R L D` (5 throws)**

| # | Throw | Ballast stops at | You end at |
|---|---|---|---|
| 1 | Right | (7,5) | (3,5), against pillar (2,5) |
| 2 | Down | (3,6) | (3,4), under pillar (3,3) |
| 3 | **Right** | **(5,4), against pillar (6,4): directly under the hatch** | grab (2,4) |
| 4 | Left | (1,4) | slide right and **grab your own ballast at (5,4)** |
| 5 | Down | (5,6) | (5,1): the hatch, win |

**What it teaches:** pillars are turning posts, and a throw is also a placement.
- The key move is throw 3. You aim it so the ballast parks exactly where your next slide needs to stop.
- It's the first time players catch a ballast they threw themselves.
- This sets up the finale: the thing you threw away comes back to save you.

**Checked by my solver:**
- One solution. Every first throw except Right can't be won from.
- It can't be solved holding 2, without the ballast at (2,4), or with any of the three pillars removed.

## Level 4: "Backstop" (10×8, holding 3)

```
   0123456789
00|##########
01|####X#####
02|#------o-#
03|#--@-----#
04|#---#----#
05|#-----o--#
06|#--#-----#
07|##########
```
You (3,3), holding 3. Ballast (7,2), (6,5). Pillar (3,6). Hatch (4,1).
- (4,3) is a one-tile launch pad under the hatch: wall below it at (4,4).

**Solution: `U L D L R D` (6 throws)**

| # | Throw | Ballast stops at | You end at |
|---|---|---|---|
| 1 | **Up** | **(3,2) on the top row; it looks like nothing** | (3,5), against pillar (3,6) |
| 2 | Left | (1,5) | grab (6,5) |
| 3 | Down | (6,6) | (6,2), top wall |
| 4 | **Left** | **(4,2), stopped by the ballast from throw 1: directly under the hatch** | grab (7,2) |
| 5 | Right | (8,2) | slide left, grab (4,2) and stop |
| 6 | Down | (4,3), the launch pad | (4,1): the hatch, win |

**What it teaches:** a thrown ballast stops against another ballast, so you can build a stopping point in mid-air.
- Every slide along row 2 otherwise ends one tile too far, at a wall.
- The surprise: the throw you made first, which looked pointless, is the backstop that makes throw 4 work.

**Checked by my solver:**
- One solution. Only Up works as a first throw.
- It can't be solved holding 2, without either ballast, or without pillar (3,6), the top-wall tile at (3,1) or the alcove wall at (6,1).
- I removed one pillar (old (2,3)) because deleting it changed nothing.

## Level 5: "Open Hatch" (10×7, holding 3): the aha level

```
   0123456789
00|##########
01|#--------#
02|#-o-o----#
03|##-@-Xo--#
04|#--------#
05|#--------#
06|##########
```
You (3,3), holding 3. Ballast (2,2), (4,2), (6,3). Pillar (1,3). Hatch (5,3).

**The setup.** For the first time, the hatch sits in open floor with nothing around it. Every slide across it overshoots.
- There's a ballast floating right next to it at (6,3), and after Level 2 it practically begs to be grabbed.
- If you grab it (throw Left first), you stop at (6,3), one tile past the exit. Now you're holding the only thing that could ever have stopped you on the hatch. The solver confirms that state can't be won.

**Solution: `R R D L U L` (6 throws)**

| # | Throw | Ballast stops at | You end at |
|---|---|---|---|
| 1 | **Right, straight at the exit** | **on the hatch (5,3), stopped by the ballast at (6,3)** | flung away to (2,3), against pillar (1,3) |
| 2 | Right again | (4,3), against the one on the hatch. You don't move: the pillar braces you. | (2,3) |
| 3 | Down | (2,5) | grab (2,2) |
| 4 | Left | (1,2) | slide right, grab (4,2) |
| 5 | Up | (4,1) | slide down and grab the ballast at (4,3), right beside the hatch |
| 6 | Left | (2,3) | slide right onto the hatch and **grab the first ballast you threw**: you stop on the exit, win |

**The aha, in one sentence:** you can't land on the exit, so you throw your gear *at* the exit first, and land on that.

**Why it works as a twist:**
- **It overturns Level 1.** Level 1 taught "never throw toward where you want to go." Here the only working first move is exactly that, and it flings you away.
- **It overturns Level 2.** Level 2 taught "grab every floating ballast." Here the one next to the exit has to be left alone, because it's the backstop.
- **It's primed from a distance.** Level 3 showed that a ballast you throw away comes back to catch you. Level 4 showed that ballast stops against ballast. Neither one put a brake on the hatch itself, so the final leap is still the player's own.

**Post-solve sentence:** "Of course: I can only stop on something, so I had to put something on the exit."

**Checked by my solver:**
- One solution. Right is the only first throw that can be won from, so the twist can't be skipped.
- It can't be solved holding 2, or without any one of the three ballasts, or without the pillar.
- Pillars in earlier drafts that did nothing were deleted. This is the tightest version I found.

---

## Sequence summary

| Level | New idea | Throws (optimal) | Solutions | First throws that work | Dead-state share |
|---|---|---|---|---|---|
| 1 Kickback | you move opposite your throw | 2 | 1 | 1 of 2 | 0.57 |
| 2 Grab | sliding into ballast = brake + refuel | 2 | 1 | 1 of 4 | 0.75 |
| 3 Leave It Where You'll Land | pillars turn you; a throw is a placement | 5 | 1 | 1 of 4 | 0.88 |
| 4 Backstop | ballast stops against ballast | 6 | 1 | 1 of 4 | 0.93 |
| 5 Open Hatch | **twist:** put the brake on the exit | 6 | 1 | 1 of 4 | 0.98 |

All grids fit in 12×12; the largest is 10×8.

## Risks and what to playtest

1. **Bracing is never taught on its own.**
   - Players see it if they fail Level 1: after the wrong throw, the next throw doesn't move them. It's also needed in Level 5, throw 2.
   - Prediction: with the BRACED preview, players get it without a lesson.
   - If testers stall at Level 5, throw 2, add a one-throw bridge level between 2 and 3. Don't add it directly before Level 5, or you hand them the leap.
2. **The Level 5 bait.** Hypothesis: at least half of new players grab (6,3) first, then undo within about 20 seconds.
   - What you want to hear when they undo is something like "wait, that one has to stay there."
   - If nobody ever grabs it, the bait is too obvious. Try moving the start so grabbing it is the nearest move.
3. **Corners and walls trap you.** In most of the reachable states you can no longer win (dead-state column above). Without fast undo, this will feel cruel.
4. **What to record per level:** solve time, undo count, and every theory testers say out loud, word for word. For Level 5, also ask "how would you explain that level to a friend?" If they can say the aha in one sentence, it works.

## How this was checked

- **Grid format:** every grid passed the skill's `grid_lint.py` with a custom legend: rectangular, known glyphs, one start, one hatch, sealed border.
- **Solvability:** the bundled Sokoban solver can't model throwing, so I wrote a small exhaustive solver (Python) for the exact rules above. It searches every reachable state and reports:
  - the shortest solution and how many solutions of that length exist;
  - which first throws can still win;
  - what happens when each pillar or ballast is deleted, or the starting count changes.
- **Every solution above was replayed throw by throw;** each table row is the solver's state after that throw.
- **What it doesn't model:** animation timing, whether players read the aiming preview, and anything about fun. That's what the playtest is for.

I can send you the solver (about 100 lines, standard library only). It's a good base for an in-game "is this level still solvable?" check, or for a level editor.
