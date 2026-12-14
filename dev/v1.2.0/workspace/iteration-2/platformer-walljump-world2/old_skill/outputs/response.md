# World 2-1: "The Crevices"

**Concept:** walls are floors you can climb. The level is a cave, so everything is closed in by a ceiling. It teaches the wall jump in four steps, each using the same move:

1. **Learn.** Climb a crevice that has a safe floor.
2. **Develop.** Climb a taller crevice.
3. **Twist.** The shaft has spikes at the bottom instead of a floor. You jump *at a wall* and the wall catches you.
4. **Mastery.** Two of those spike shafts in a row, then the flag.

Size: **100 × 19 tiles** (1600 × 304 px). Expected first clear is about 70–80 s.

## The map (paste this)

```
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
---------------XX--------------------XX-----------------XX-----------------XX-------XX--------------
---------------XX--------------------XX-----------------XX-----------------XX-------XX--------------
---------------XX--------------------XX-----------------XX------C----------XX-------XX----------F---
---------------XX--------------------XX-----------------XX---XXXXXXXX------XX-------XX---XXXXXXXXXXX
---------------XX--------------------XX-o---------------XX---XXXXXXXX------XX------------XXXXXXXXXXX
---------------XX--------------------XX-------C---------XX-o-XXXXXXXX-o----XX----------o-XXXXXXXXXXX
---------------XX--------------------XX---XXXXXXXXXX---------XXXXXXXX------XX------------XXXXXXXXXXX
---------------XX-o------------------XX-o-XXXXXXXXXX---------XXXXXXXX------XX-o----------XXXXXXXXXXX
---------------XX--------------------XX---XXXXXXXXXX-------o-XXXXXXXXXX----XX----C-------XXXXXXXXXXX
---------------XX---XXX---XXX--------XX---XXXXXXXXXX---------XXXXXXXXXX---------XXXXXX---XXXXXXXXXXX
---------------XX-o-XXX---XXX--------XX-o-XXXXXXXXXX---------XXXXXXXXXX---------XXXXXX---XXXXXXXXXXX
---------------XX---XXX---XXX-o------XX---XXXXXXXXXXXXXXXX---XXXXXXXXXX-o-------XXXXXX---XXXXXXXXXXX
--------o-----------XXX-o-XXX-------------XXXXXXXXXXXXXXXX---XXXXXXXXXX---------XXXXXX---XXXXXXXXXXX
-------o-o--------o-XXX---XXX--o--------o-XXXXXXXXXXXXXXXX---XXXXXXXXXX---------XXXXXX---XXXXXXXXXXX
--------------------XXX-o-XXX-------------XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXX---XXXXXX---XXXXXXXXXXX
--@-----------------XXXXXXXXX----C--------XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXX-o-XXXXXX---XXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXX-o-XXXXXX---XXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX^^^XXXXXXXXXXXXXXXX^^^XXXXXX^^^XXXXXXXXXXX
```

Coordinates below are (col,row), counted from 0 at the top-left. `@`, `C`, `F` and `o` mark the cell the object sits in, which is the player's feet cell standing on the tile below. The map contains 1 start, 1 flag, 4 checkpoints, 22 coins and 3 spike strips. A ruled copy for reading coordinates is at the end.

## How it plays, beat by beat

All numbers are in tiles and come from your kit: apex **H = 3.5** and running jump **D = 5**.

| Beat | Where | What the player does | Why it's built this way |
|---|---|---|---|
| **Run-in** | cols 0–14 | Runs and hops a 3-coin arc. The first crevice is already in view. | Gives a calm warm-up. The wall jump unlocked when the world started, so the player is primed to try it. |
| **1. Learn: crevice** | cols 15–28 | Walks under a hanging rock (cols 15–16, rows 1–12) into a **3-wide crevice** (cols 17–19). The cliff on the right (top row 10) is **7 tiles high**, so they wall-jump up between the rock and the cliff. | **The wall jump can't be skipped:** 7 tiles is 200% of your apex, so nobody mistakes it for a hard normal jump. **Failure is free:** the crevice has a solid floor, so a botched kick just drops you back to the start of the climb. Coins at (18,14), (18,11) and (18,8) form a column that says "up". The first one is reachable with a normal jump, which gets the player into the crevice. |
| **Plateau + well** (optional) | cols 20–28 | A **3-wide, 6-deep well** in the plateau (cols 23–25) holds 2 coins. Hop over it, or drop in and climb out. | Free practice that starts *from inside* a shaft. The gap is only 3 tiles (60% of D), so skipping it is easy. You can't get stuck: you can always wall-jump out. |
| **Rest → C1** (33,16) | cols 29–36 | Drops 7 tiles onto flat ground, following a coin trail. | Lets the player breathe and saves progress. |
| **2. Develop: tall crevice** | cols 37–51 | Same hanging-rock-plus-cliff shape, but the cliff is **10 tiles high** (top row 7). Four coins in a column up to (40,5). | Changes only one thing: the climb is longer, which turns a single kick into a rhythm (about 4 kicks on the strictest model). The floor is still safe. |
| **Plateau → C2** (46,6) | cols 42–51 | Rest. From here the spike strip at (58–60,18) is visible ahead. | Puts a checkpoint right before the first real risk, and shows the hazard about 1 s before the player commits to it. |
| **3. Twist: catch the wall** | cols 52–68 | Drop 5 to a ledge (top row 12). The way on is a **shaft with no floor** (cols 58–60) with spikes at the bottom. A small rock (cols 56–57, rows 1–6) hangs over the ledge's edge. The cliff beyond (top row 4) is 8 tiles above the ledge. The player **jumps off the ledge straight at the far wall**, clings to it, kicks back to the hanging rock, and climbs out. | This is a new use of the same move: until now a climb always started from the floor, and here the wall replaces the floor. The hanging rock's underside leaves a 5-row opening, so the take-off is never blocked. Coins at (59,9) and (59,6) trace the line. If you fall, you respawn at C2 about 2–3 s away. |
| **High rest → C3** (64,3) | cols 61–68 | Rest at the top. Then two committed drops (5, then 6 tiles) past coins at (70,6) and (72,12) to the mastery floor. | The flag cliff is visible from here. The drops are big enough that they clearly read as one-way. |
| **4. Mastery: two shafts** | cols 71–99 | **Shaft A** (cols 77–79, spikes) is entered the same way as the twist, from under a hanging rock (cols 75–76, rows 1–9), and leads up to a 6-wide ledge with **C4** (81,9). **Shaft B** (cols 86–88, spikes) starts from that ledge, under a third rock (cols 84–85, rows 1–4), and leads up to the flag cliff (top row 4). **F** is at (96,3). | Puts two floorless climbs back to back with only a short ledge between them. That is the mastery test, and there are no new elements. C4 keeps every retry under about 3 s. |
| **Optional risk coins** | (78,16), (78,17) | Two coins low in Shaft A, just above the spikes. | Optional extra difficulty. To get them you go low and climb all the way back up, so you'll only try once you trust the move. |

**One visual rule throughout:** every climb is a hanging rock plus a cliff with a 3-wide gap between them (2 tiles of travel for a 1-wide player). Once the player recognises that shape, they know a climb is coming. Every wall that should *not* be climbable from the ground is at least 5 tiles tall (143%+ of your apex), and nothing is 4 tiles high, so no ledge looks "almost jumpable".

```mermaid
flowchart LR
  S[Start F0 i1] --> L1[Learn: crevice, safe floor i2]
  L1 --> P1[Plateau + optional well i1]
  P1 -.->|↓drop 7| C1[Rest C1 i1]
  C1 --> D[Develop: 10-tall crevice i3]
  D --> C2[Plateau C2 i1]
  C2 -.->|↓drop 5| T[Twist: catch the wall over spikes i4]
  T --> C3[High rest C3 i1]
  C3 -.->|↓drop 5, 6| MA[Mastery shaft A i4]
  MA --> C4[Ledge C4 i2]
  C4 --> MB[Mastery shaft B i5]
  MB --> F[Flag]
```

## Things to set in your engine

- **Wall-jump numbers.** You didn't give them, so I assumed: the player clings or slides on touching a wall, and a kick rises about one full jump while pushing away at running speed. The 3-wide shafts depend on a kick carrying the player 2 tiles sideways before they drop about 1 tile. If your kick is weaker, narrow the shafts to 2 wide: delete one column from each gap.
- **Camera.** The map is 19 rows, which is taller than a typical 11–14-tile-high view. I suggest:
  - On the ledges before the twist and Shaft A, frame low enough that the spike strip (row 18) is visible. It must be seen before the player jumps.
  - In shafts, follow the player vertically with an upward lead so the next handhold is on screen.
  - Never show below row 18.
- **Coyote time (6 frames)** doesn't matter much here: every take-off is from a wide, flat ledge. It just makes the "run off the ledge into the shaft" entry forgiving.
- **Checkpoints:** C1–C4 as placed. With your run speed I assumed about 8 tiles/s, which keeps the replay before each spike section at 3–4 s.

## How it was checked

- **Map format:** the map passes the bundled `grid_lint.py`: 100 × 19, every row the same width, only your glyphs, one `@`, one `F`.
- **Reachability:** checked with the bundled `platformer_reach.py`, using a kit built from your numbers. I ran it under two wall-jump models, because I don't know yet whether your wall jump lets the player steer back to the same wall:
  - **Steering back allowed** (one wall alone is climbable): the flag can be reached, and all 22 coins and 4 checkpoints are reachable. There are no softlock pits. No jump goes over 90% of the kit; the hardest move is 29%.
  - **No air steering** (you need two walls, the stricter case): the flag can still be reached, again with all 22 coins and 4 checkpoints. There are no softlock pits. The hardest move is 57% of the kit, which is routine difficulty. An earlier draft needed 86% kicks in the twist and mastery; I adjusted the rock heights and ledge heights to bring that down.
- **Teaching test:** I reran the checker with the wall jump removed from the kit. For the whole level, and for each of the four beats cut out on its own, the flag can be reached with the wall jump and *cannot* be reached without it, under both models. So no beat can be cheesed with normal jumps.
- **Pacing:** the bundled `beat_lint.py` passes on the beat chart. Peaks have rests on both sides, there is one new concept (only in Learn), every spike section has a checkpoint before it, and each retry costs at most about 4 s.
- **Not checked:**
  - Your real wall-jump physics (kick strength, slide speed, wall-stick time)
  - Momentum and acceleration
  - The camera
  - How readable the hanging rocks are once art is applied

  These are the playtest questions. Watch where testers first try a wall jump in the Learn crevice. Count deaths at the twist: if most players die more than about 3 times there, widen the hanging rock's opening or add a coin closer to the far wall.

### Ruled copy (for reading coordinates only; paste the block above, not this one)

```
   0         1         2         3         4         5         6         7         8         9
   0123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789
00|XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
01|---------------XX--------------------XX-----------------XX-----------------XX-------XX--------------
02|---------------XX--------------------XX-----------------XX-----------------XX-------XX--------------
03|---------------XX--------------------XX-----------------XX------C----------XX-------XX----------F---
04|---------------XX--------------------XX-----------------XX---XXXXXXXX------XX-------XX---XXXXXXXXXXX
05|---------------XX--------------------XX-o---------------XX---XXXXXXXX------XX------------XXXXXXXXXXX
06|---------------XX--------------------XX-------C---------XX-o-XXXXXXXX-o----XX----------o-XXXXXXXXXXX
07|---------------XX--------------------XX---XXXXXXXXXX---------XXXXXXXX------XX------------XXXXXXXXXXX
08|---------------XX-o------------------XX-o-XXXXXXXXXX---------XXXXXXXX------XX-o----------XXXXXXXXXXX
09|---------------XX--------------------XX---XXXXXXXXXX-------o-XXXXXXXXXX----XX----C-------XXXXXXXXXXX
10|---------------XX---XXX---XXX--------XX---XXXXXXXXXX---------XXXXXXXXXX---------XXXXXX---XXXXXXXXXXX
11|---------------XX-o-XXX---XXX--------XX-o-XXXXXXXXXX---------XXXXXXXXXX---------XXXXXX---XXXXXXXXXXX
12|---------------XX---XXX---XXX-o------XX---XXXXXXXXXXXXXXXX---XXXXXXXXXX-o-------XXXXXX---XXXXXXXXXXX
13|--------o-----------XXX-o-XXX-------------XXXXXXXXXXXXXXXX---XXXXXXXXXX---------XXXXXX---XXXXXXXXXXX
14|-------o-o--------o-XXX---XXX--o--------o-XXXXXXXXXXXXXXXX---XXXXXXXXXX---------XXXXXX---XXXXXXXXXXX
15|--------------------XXX-o-XXX-------------XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXX---XXXXXX---XXXXXXXXXXX
16|--@-----------------XXXXXXXXX----C--------XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXX-o-XXXXXX---XXXXXXXXXXX
17|XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXX-o-XXXXXX---XXXXXXXXXXX
18|XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX^^^XXXXXXXXXXXXXXXX^^^XXXXXX^^^XXXXXXXXXXX
```
