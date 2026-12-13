# World 2-1: "Climb Inside"

**The idea:** in World 1 a tall wall meant "stop" and a deep pit meant "die". This level overturns both, one at a time, until the player trusts that two walls close together are a ladder. **Signature moment:** *"The tower ahead was covered in spikes, so I dropped into the pit next to it, walked in through a door at the bottom and climbed up the inside."*

Every climb on the main path is the same readable shape: **a 3-tile-wide shaft between two plain walls, entered through a doorway at the bottom.** That shape gets reused four times, and each time one thing changes.

## The map (98 × 20 tiles, paste-ready)

```
XXXXXXXXXXXXX---X--------------------------------------------------------------------------------X
XXXXXXXXXXXXX---X--------------------------------------------------------------------------------X
XXXXXXXXXXXXX---X----------------------X----------------^X---X-----------------------------------X
XXXXXXXXXX------X----------------------X----------------^X---X-------------^X--------------------X
XXXXXXXXXXoo----X----------------------X----------------^X-o-X-------------^X-------o-o---F------X
XXXXXXXXXXXXX---X----------------------X----------------^X---X-------------^X-o-XXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXX--------------------------X----------------XX---X-------------^X---XXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXX--------C-----------------X------C---------XX---X-------------^X^--XXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXX--oXXXXXXXXXXXX-----------X---XXXXXXXX-----XX-o-XXXX----------^X---XXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXX---XXXXXXXXXXXX-----------X---XXXXXXXX-----XX---XXXX----------^X-o-XXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXo--XXXXXXXXXXXX-----------X-o-XXXXXXXX--o--XX---XXXX-----------X---XXXXXXXXXXXXXXXXXX
X-----------X---XXXXXXXXXXXXXXX--------X---XXXXXXXX-----XX---XXXX-----------X--^XXXXXXXXXXXXXXXXXX
X-----------X--oXXXXXXXXXXXXXXX--------X---XXXXXXXX-----XX-o-XXXXXXX--------X---XXXXXXXXXXXXXXXXXX
X-----------X---XXXXXXXXXXXXXXX--------X-o-XXXXXXXX--o--XX---XXXXXXX--------X-o-XXXXXXXXXXXXXXXXXX
X-----------Xo--XXXXXXXXXXXXXXXXXX-----X---XXXXXXXX-----XX---XXXXXXX--------X---XXXXXXXXXXXXXXXXXX
X---------------XXXXXXXXXXXXXXXXXX---------XXXXXXXX----------XXXXXXX------------XXXXXXXXXXXXXXXXXX
X-@---o-o-------XXXXXXXXXXXXXXXXXX---------XXXXXXXX------o---XXXXXXX--C-o-------XXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX^^^XXXXXXXXXXXXXXXXXX
```

Coordinates below are `(col,row)` with the origin at the top left and row 0 at the top. A ruled copy is in the appendix.

- **Start** `@` (2,16). **Flag** `F` (90,4). **Checkpoints** `C` (21,7), (46,7), (70,16). **Coins:** 22.
- **Spike facing** (in case your converter needs a direction): column 56 rows 2–5 and column 75 rows 3–9 point **left** (they're the outer faces of the tower and the last pillar). (79,11) points **left** and sticks out from the right wall. (77,7) points **right** and sticks out from the left wall. (77–79,19) point **up**.
- Columns 40–42 are a bottomless pit. Columns 0 and 97 are boundary walls.

## How it teaches the wall jump (four beats)

| Beat | Where (cols) | What changes | If you fail |
|---|---|---|---|
| **Learn: the Chimney** | 13–15 | First shaft. It has a solid floor, it's 9 tiles tall, and you walk in through a doorway from the start cave. It's the only way out of the cave. | You drop back onto the floor and lose nothing |
| **Develop: the shaft over the pit** | 39–43 | Same doorway and the same 3-wide shaft, but the **floor is gone**: you have to jump from the doorway and catch the far wall in mid-air | Pit, respawn at C1 (about 3.5 s) |
| **Twist: inside the spike tower** | 51–61 | The climb is **inside** the tower. The outside is spiked and too tall to jump, so the way up is to **drop into the pit** beside it (it has a floor), go through the door at its base and climb 14 tiles inside | Respawn at C2 (about 2.5 s) |
| **Mastery: the thorn shaft** | 76–80 | Mid-air entry over a **spiked** pit, plus two spike nubs on alternate walls (79,11) and (77,7). You have to **switch walls** to get past them instead of hugging one side | Respawn at C3 (about 2 s) |

Rests sit between the beats. Plateau 1 at C1 comes after the first climb and is the first "look how high I am" moment. Plateau 2 at C2 is where the tower and the flag summit first come into full view. The tower roof is the high point of the level, and from it you drop down a set of ledges to C3.

**Why it's built this way**
- **The lesson can't be skipped.** The cave has a ceiling and the first wall is 9 tiles tall, so jumping (3.5) can't get you out. The checker confirms the level can't be finished without the wall jump, even if you later raise the jump to 5 tiles high and 7 long.
- **The first lesson costs nothing.** Learn has a floor, a coin zigzag traces the climb, and light falls down the shaft from above. That's two cues and no death.
- **Each beat repeats a shape the player knows.** The doorway and 3-wide shaft come back every time, so the player knows "this is a climb" before they start. Each beat changes one thing: floor, then entry, then direction, then hazards.
- **The twist breaks a World 1 rule fairly.** Dropping into a pit used to mean death. Here the pit floor is shown, coins at (53,10) and (53,13) lead down into it, and the doorway is on screen as you land. The outer spikes only cover rows 2–5, so a nervous running jump off plateau 2 hits the plain wall below them and slides safely into the pit instead of dying. The well is 5 wide for the same reason.
- **Spikes always mean "not this face".** The same rule is used on the tower and on the last pillar, whose outer face is spiked so you can't climb over it and skip the thorn shaft.
- **Nothing is near the limits of your kit.** The hardest required move uses 43% of the jump envelope. Difficulty comes from the wall-jump context, not from long gaps. That's right for a world-opening level.
- **Optional extras:** keep climbing past the exit window in the first shaft to reach a 2-coin alcove at (10–11,4). In the thorn shaft, the coins between the nubs are a riskier line.

## Assumptions (please check)

| Kit value | Used |
|---|---|
| Tile 16 px; hitbox 1×2 tiles; jump 3.5 high, 5 long; coyote 6 frames (0.1 s at 60 fps) | from your brief |
| Wall jump works on **any plain solid face**; spikes can't be clung to | assumed |
| Run speed about 8 tiles/s (128 px/s); respawn about 1 s | assumed, only used for retry times |
| Single-wall climbing (kick off, steer back to the same wall) | the checker allows it. Every main-path climb also has a second wall 3 tiles away, so the level works without it too. |

If your wall jump kicks you much further than about 2 tiles, or the shafts feel cramped, widen every shaft by 1 tile. They're built from the same parts, so the change applies everywhere the same way.

## Camera notes
- In the shafts, look ahead **upward** and frame the exit window early.
- On plateau 2, pan **down** so the well floor at row 17 and the tower door are visible before the player drops. This is the one blind spot to watch for.
- From the tower roof, show the C3 ledges below.

## Pacing

| # | Beat | Intensity | Expected deaths | Replay (s) | Checkpoint |
|---|---|---|---|---|---|
| 1 | Cave start | 1 | 0 | 0 | start |
| 2 | Learn: Chimney | 2 | 0 | 0 | |
| 3 | Plateau 1 | 1 | 0 | 0 | C1 |
| 4 | Develop: shaft over pit | 3 | 1 | 3.5 | |
| 5 | Plateau 2, tower reveal | 1 | 0 | 0 | C2 |
| 6 | Twist: inside the tower | 3 | 0.5 | 2.5 | |
| 7 | Tower roof, descent | 1 | 0 | 0 | C3 |
| 8 | Mastery: thorn shaft | 4 | 2 | 2 | C3 |
| 9 | Summit, flag | 1 | 0 | 0 | |

A first run should take roughly 60–90 seconds.

## What was verified
- **Format:** checked by script, 98×20, all rows the same width, one start, one flag.
- **Reachability:** checked by script with your kit. The flag can be reached, all 22 coins and all 3 checkpoints can be reached, there are no softlock pits, and no required jump goes over 90% of the kit (the hardest uses 43%).
- **Teaches the wall jump:** checked by script. The flag is reachable with the wall jump and unreachable without it.
- **Twist can't be bypassed:** checked by script. With the tower door sealed, the flag is unreachable.
- **Pacing:** checked by script. Rest comes around every peak, the retry cost per beat is within budget, and there's a checkpoint before each hard beat.
- **Not machine-checked:** whether the climbs also work in a game *without* single-wall climbing (I checked that by hand: every climb has two walls 3 tiles apart), human timing around the spike nubs, and the camera. The checker also doesn't model acceleration or exact wall-kick distance, so put the thorn shaft in your build early.

## Playtest questions
1. Do at least 7 of 8 new players climb out of the first shaft within 20 s without a text prompt? Watch for players who keep jumping straight up.
2. Do players drop into the tower well within 3 tries, and do most of them say something like "oh, it's inside"? Watch for deaths on the outer spikes. More than one per player means the door needs a stronger cue.
3. Do deaths in the thorn shaft average 2 or fewer? If they're much higher, move the nubs 1 tile further apart vertically.

---

### Appendix: ruled grid (for reading coordinates, don't paste this one)

```
   0         1         2         3         4         5         6         7         8         9
   01234567890123456789012345678901234567890123456789012345678901234567890123456789012345678901234567
00|XXXXXXXXXXXXX---X--------------------------------------------------------------------------------X
01|XXXXXXXXXXXXX---X--------------------------------------------------------------------------------X
02|XXXXXXXXXXXXX---X----------------------X----------------^X---X-----------------------------------X
03|XXXXXXXXXX------X----------------------X----------------^X---X-------------^X--------------------X
04|XXXXXXXXXXoo----X----------------------X----------------^X-o-X-------------^X-------o-o---F------X
05|XXXXXXXXXXXXX---X----------------------X----------------^X---X-------------^X-o-XXXXXXXXXXXXXXXXXX
06|XXXXXXXXXXXXX--------------------------X----------------XX---X-------------^X---XXXXXXXXXXXXXXXXXX
07|XXXXXXXXXXXXX--------C-----------------X------C---------XX---X-------------^X^--XXXXXXXXXXXXXXXXXX
08|XXXXXXXXXXXXX--oXXXXXXXXXXXX-----------X---XXXXXXXX-----XX-o-XXXX----------^X---XXXXXXXXXXXXXXXXXX
09|XXXXXXXXXXXXX---XXXXXXXXXXXX-----------X---XXXXXXXX-----XX---XXXX----------^X-o-XXXXXXXXXXXXXXXXXX
10|XXXXXXXXXXXXXo--XXXXXXXXXXXX-----------X-o-XXXXXXXX--o--XX---XXXX-----------X---XXXXXXXXXXXXXXXXXX
11|X-----------X---XXXXXXXXXXXXXXX--------X---XXXXXXXX-----XX---XXXX-----------X--^XXXXXXXXXXXXXXXXXX
12|X-----------X--oXXXXXXXXXXXXXXX--------X---XXXXXXXX-----XX-o-XXXXXXX--------X---XXXXXXXXXXXXXXXXXX
13|X-----------X---XXXXXXXXXXXXXXX--------X-o-XXXXXXXX--o--XX---XXXXXXX--------X-o-XXXXXXXXXXXXXXXXXX
14|X-----------Xo--XXXXXXXXXXXXXXXXXX-----X---XXXXXXXX-----XX---XXXXXXX--------X---XXXXXXXXXXXXXXXXXX
15|X---------------XXXXXXXXXXXXXXXXXX---------XXXXXXXX----------XXXXXXX------------XXXXXXXXXXXXXXXXXX
16|X-@---o-o-------XXXXXXXXXXXXXXXXXX---------XXXXXXXX------o---XXXXXXX--C-o-------XXXXXXXXXXXXXXXXXX
17|XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXX
18|XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXX
19|XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX^^^XXXXXXXXXXXXXXXXXX
```

To re-check the level after edits (with the level-design skill's scripts):
`python3 -I scripts/platformer_reach.py level.txt --kit '{"jump_height":3.5,"jump_distance":5,"player_width":1,"player_height":2,"air_control":true,"coyote_time":0.1,"wall_jump":true}' --teaches wall_jump`
