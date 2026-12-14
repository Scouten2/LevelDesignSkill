# LODESTONE: you never touch anything

**The idea:** you are magnetic. You can only walk, and you can't push or grab. After every step, the nearest stone in each of your four lines of sight slides toward you. It's a tug-of-war, though: **the lighter side moves.** One stone is lighter than you, so it comes to you. Two touching stones weigh the same as you, so nothing moves and you both strain. Anything heavier pulls *you*, and you fly across pits to it.

**The signature moment (level 5):** *"There's no idol in the last level. You can't fill the chasm because you're one stone short. Then it clicks: two stones tied with me, so three should beat me. I lined them up, stepped into their row, and they yanked me across."* For four levels, stones were things you move and idols were things that move you. In level 5 you build your own idol.

Why it isn't Sokoban plus a gimmick: the player never touches an object. Every puzzle is about **where you stand**, meaning which lines you are in and in what order you enter them. The usual Sokoban rule that corners are fatal doesn't exist here. The hazard is the reverse: walking past something you didn't mean to pull. The closest existing ideas are Zelda's hookshot and Magnesis. Lodestone differs in three ways: the pull is automatic, it acts on everything in your lines at once, and weight decides whether the stone moves or you do.

---

## Rules (what to implement)

Each turn:

1. **Move** one tile up, down, left or right. You can't enter walls, bars, pits, stones or idols.
2. **Settle.** Look along each of your 4 lines to the nearest stone or idol. Only walls block the look; floor, pits, bars and the exit don't. That object plus any stones **touching it directly behind it on the same line** form a *chain*. A stone weighs 1, you weigh 2, and an idol is always heavier than you.
   - **Chain of 1:** it slides toward you. It stops when it hits something solid (wall, bars, stone, idol, you). If it crosses a pit, it drops into the first pit on its way and that pit becomes floor.
   - **Chain of 2:** a tie. Nothing moves; play a strain animation on both sides.
   - **Chain of 3 or more, or any chain with an idol:** **you** fly toward it, over pits, and stop next to the first solid thing. If more than one line is heavy, you're held in place.
   - Light stones slide first, then you fly. Repeat until nothing moves.
3. **Win** by standing on the exit. Ending a flight over a pit means you fall (no level here can produce that, but define it).

**Bars** (`H`) let the pull through but not bodies. That makes them the "catcher" you use to park stones where you can't walk.

**Invariants the player can always trust:** pulls only travel along straight lines; only the nearest thing in a line counts; settling is instant and deterministic. **Undo and restart are required:** in level 5, 82% of reachable states can no longer be won.

## Legend (all levels)

| Glyph | Meaning |
|---|---|
| `#` | wall (blocks movement and the pull) |
| `.` | floor |
| `~` | pit (you and stones can't walk in; a stone sliding over it falls in and fills it; you fly over it) |
| `H` | bars (pull passes through; you and stones can't) |
| `o` | stone (weight 1) |
| `I` | idol (fixed in place, heavier than you) |
| `@` | player start |
| `E` | exit |

Coordinates are `(col,row)` with the origin at the top left. Solutions use U/D/L/R for one step each.

---

## Level 1: "Come Here" (10×5)

```
   0123456789
00|##########
01|#@..#....#
02|#...~..o.#
03|#...#..E.#
04|##########
```
Player (1,1); stone (7,2); pit (4,2); exit (7,3).

**Solution (8 moves):** `D RRRR D RR`. Stepping down to (1,2) puts you in the stone's row. It slides toward you and drops into the pit, which makes a bridge. Walk across to the exit.

**Teaches:** stones come to you along a straight line. Walls block the pull: at the start the wall at (4,1) hides you, so nothing happens until you step into the open row. A stone that crosses a pit fills it.

*Checked by script:* solvable in 8 moves; teaching-level easy (an aimless random player wins 67% of the time, which is intended here).

## Level 2: "Through the Bars" (10×6)

```
   0123456789
00|##########
01|#....#.oE#
02|#....~...#
03|#@...#HHH#
04|#........#
05|##########
```
Player (1,3); stone (7,1); pit (5,2); exit (8,1); bars (6,3) (7,3) (8,3).

**Solution (17 moves):** `D RRRRRR LLL UU RR U RR`.
1. Walk along the bottom corridor until you are under column 7. The pull goes through the bars, and the stone slides down until the bars stop it at (7,2). It is now in the pit's row.
2. Walk back and up to (4,2). The stone slides across and fills the pit at (5,2).
3. Walk in to the exit.

**Teaches:** bars catch stones, so you can **park a stone with one pull and use it with a second pull from another angle**. This two-axis move is the building skill that level 5 depends on.

*Checked by script:* solvable in 17 moves, no losing states.

## Level 3: "Tug of War" (10×7)

```
   0123456789
00|##########
01|#@...#..E#
02|#....~oo.#
03|#....#...#
04|#....#HHH#
05|#........#
06|##########
```
Player (1,1); stones (6,2) (7,2); pit (5,2); exit (8,1); bars (6,4) (7,4) (8,4).

**Solution (19 moves):** `DDDD RRRRR LL UUU RR U RR`.
1. Most players walk into row 2 first. The touching pair is a chain of 2, so it's a tie: you and the stones strain and nothing moves. This is the lesson.
2. Go under column 6 **only**. The front stone drops to (6,3), which breaks up the pair.
3. Return to row 2. The remaining stone is now a chain of 1, so it slides and fills the pit. Walk to the exit.

**Teaches:** two touching stones tie with you. **Weight is counted along your line:** a horizontal pair is 2 when you look along its row but only 1 when you look down its column, so pull from the side to split it. **Trap:** walking under both columns pulls both stones out of row 2, and the level is lost (confirmed by script). Undo.

*Checked by script:* solvable in 19 moves; one irreversible trap on the solution path.

## Level 4: "The Idol" (12×7)

```
   0         1
   012345678901
00|############
01|#...~~~..E.#
02|#@..~~~oo.I#
03|#...~~~....#
04|#...~~~HHHH#
05|#..........#
06|############
```
Player (1,2); stones (7,2) (8,2); idol (10,2); exit (9,1); 3-wide chasm (cols 4–6, rows 1–4); bars (7..10,4).

**Solution (17 moves):** `DDD RRRRRR LLLL UUUU`.
1. At the start you're already in the idol's row, but the pair in front of it is nearer and ties with you. The idol is hidden behind it.
2. Go under column 7. The front stone drops to (7,3).
3. Go back and up column 3. The dropped stone falls into the chasm at (6,3). Then in row 2 the last stone is alone and falls into (6,2).
4. Now the idol is the nearest thing in your row. It pulls you across the chasm to (9,2). Step up to the exit.

**Teaches:** heavier things move **you**, and you fly over pits. Only the nearest thing in a line counts. The idol's art should look like **three stones fused together**. That's a promise the player only understands in level 5.

*Checked by script:* solvable in 17 moves. The script flags this level as easier than level 3. That's on purpose: it's a breather that introduces the new element before the finale. It can't move earlier because it needs the tie from level 3.

## Level 5: "Make Your Own Idol" (12×9)

```
   0         1
   012345678901
00|############
01|#..~~~~H.o.#
02|#..~~~~H.o.#
03|#.#~~~~H..o#
04|#.#~~~~....#
05|#..~~~~E...#
06|#..~~~~#HHH#
07|#@.........#
08|############
```
Player (1,7); stones (9,1) (9,2) (10,3); exit (7,5); 4-wide chasm (cols 3–6, rows 1–6); bar fence (7,1..3); bar floor (8..10,6). There is **no idol.**

**Intended solution (29 moves):** `UUUUU DDDDD RRRRRRRRR LLLLLLLL UU`.
1. Walk up the left column to (1,2). The wall stubs at (2,3) and (2,4) hide you from row 3 on the way. In row 2, stone (9,2) is alone along that line, so it slides left and the fence catches it at (8,2). This is the key move: it breaks up the vertical pair in column 9.
2. Go back down and walk the whole bottom corridor. Each column now holds exactly one stone, so each drops onto the bars: (8,5), (9,5), (10,5). Together they make a **horizontal chain of three** in the exit's row.
3. Walk back and up to (2,5). Three stones outweigh you. **They yank you across the chasm onto the exit.**

(Pulling (9,1) to the fence from row 1 instead of row 2 also works. Every shortest solution starts with one of these two splits.)

**Why it's an aha and not a walk:**
- **The wrong idea is the obvious one.** "Fill the chasm" can't work: the chasm is 4 wide and you have 3 stones. And because stones only move toward you, you can't even line them up to try.
- **The natural first move kills the level.** If you sweep the corridor first, the column-9 pair ties and won't come, and only the column-10 stone drops into row 5. When you walk back up, it slides into the chasm, and with 2 stones left the level is lost (confirmed by script). The player sees exactly why.
- **It almost happens.** Split the pair but drop only two stones, and you strain against them in row 5: a tie, like level 3. The level is still winnable from here (confirmed by script). That strain is the hint: two ties, so three wins.
- **Every piece was taught earlier:** the pull (1), parking against bars (2), the tie and splitting from the side (3), flying to something heavy (4). The only new thing is the conclusion, and the idol's three-stone art set it up.

*Checked by script:* solvable in 29 moves; there are only 3 shortest move sequences, and all of them split the column-9 pair from row 1 or row 2 first. **Unsolvable when stone chains can't pull you**, so the homemade idol is required. An aimless random player wins only 3.3% of the time, compared with 11–67% on levels 1–4. 82% of states are dead ends.

---

## What each level teaches

| # | New concept | Develops |
|---|---|---|
| 1 | pull + fill a pit; walls block the pull | |
| 2 | bars catch stones | two-step positioning |
| 3 | pairs tie; weight is counted along your line | splitting from the side; avoiding pulls you don't want |
| 4 | idols pull you over pits | the nearest object hides what's behind it |
| 5 | (conclusion) three stones = an idol | everything combined |

## Playtest hypotheses (test these first)

1. **Most important:** ≥60% of players who solve L5 can say *why* it worked ("three stones are heavier than me") without a prompt. **Risk:** a player tries to "fill" row 5 with all three stones and gets yanked across by accident. That is still delightful but less earned. If it happens a lot, move the bar floor so the three stones land one row *off* the exit row, which forces a deliberate final arrangement.
2. The tie in L3 reads as "too heavy" and not "broken". This depends on the strain animation: you lean, the stones rattle, maybe a rope-creak sound. If testers say "bug", add a visible 2-vs-2 tug indicator.
3. Players notice in L1 that walls block the pull. L5 relies on it quietly when you walk up behind the wall stubs.
4. L4's idol art ("three fused stones") is noticed before L5. Ask after L4: "What is the idol made of?"
5. Undo is used heavily in L3 and L5 and never feels punishing. Undo should be one key and instant.

**Known weak spot:** L5 is 29 moves but has only one real decision. The script warns it is "mostly walking", because the corridor sweep is long. If it drags in testing, shorten the corridor or move the start to the corridor's middle.

---

### Appendix: verification
The rules above were written as a rules file for an exhaustive solver. Each grid was format-checked (rectangular, known glyphs, sealed, one start, one exit), and all five levels were solved together with the intended solutions above. Every intended solution was legal, won, and was optimal (no shorter route exists). Summary:

| Level | Optimal moves | Reachable states | Dead-state share | Irreversible traps on path | Random-player win rate |
|---|---|---|---|---|---|
| 1 | 8 | 25 | 0.00 | 0 | 0.67 |
| 2 | 17 | 57 | 0.00 | 0 | 0.27 |
| 3 | 19 | 386 | 0.06 | 1 | 0.11 |
| 4 | 17 | 105 | 0.00 | 0 | 0.61 |
| 5 | 29 | 391 | 0.82 | 1 | 0.03 |

L5 with "chains of 3+ pull you" switched off: unsolvable. **Not modelled:** animation timing, how readable the tie is, and how players perceive simultaneous pulls. Those are what the playtest is for.

Runners-up I considered and dropped: **lantern bridges** (light holds up pits and your own body casts a shadow that drops the bridge ahead of you; striking, but too little to manipulate for a whole game) and **the rake** (the path you walk becomes a groove that stones later follow; a great fantasy, but the starting states were hard to read).
