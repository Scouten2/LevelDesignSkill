# Three KZ-style climb courses: Easy (T1), Medium (T3), Hard (T5)

All three courses use your kit and nothing else: run, jump, crouch-jump and ladders. They share the same shape: three rooms in an L or U, a checkpoint pad in each doorway, and a teleport floor under everything. That way the only thing that changes between courses is the difficulty dials, and you can lay them side by side in one map.

## The kit I designed to

| Kit | Value | Source |
|---|---|---|
| Units | Source-style units (u) | yours |
| Player width | 32 u | yours |
| Player height | 72 u standing | assumed (CS standard) |
| Running jump | 240 u flat gap, 56 u apex | yours |
| Crouch-jump | 240 u, 65 u apex (56 + 9) | yours |
| Fall damage | from about 210 u, lethal at about 650 u | assumed (CS-like), and it doesn't matter here: misses hit a teleport trigger |
| Ladders | climb any height, no gap | yours |

How I read your numbers:
- **240 is an edge-to-edge gap.** It's the widest block a flat running jump clears.
- **Rises reduce reach.** A jump onto a block 32 u higher clears only about 199 u (same parabola, landing earlier). Every percentage below already accounts for this.
- **"Use" means % of the move.** It's the share of the jump's reach (or its height, whichever is tighter) that a gap needs.
- **240 is your maximum, not the distance players make 9 times in 10.** If testers reliably make only about 225, the Hard course's 90% jumps become about 96%. Build a gap-ladder test room first (gaps of 120 / 180 / 216 / 230 / 240 u, rises of 40 / 56 / 62 / 65 u) and check.

**Shared rules for all three courses:**
- **Crouch-jump gate look.** Every rise of 60–62 u can't be done with a plain jump (107–111% of the 56 u apex) but works with a crouch-jump. Give every such face the same yellow pipe band, so players learn "pipe = duck".
- **Jumps run straight.** Inside each room all jumps go in one line, so players keep their run speed. Turns happen only on the big 192×192 checkpoint pads, where there's room to set up again.
- **Teleport floor.** The trigger sits about 32 u above the room floor, so a miss teleports the player before any fall damage. A teleport always lands the player facing forward.
- **Walls between rooms.** Rooms are separated by full walls, and the doorway is only as wide as the checkpoint pad. These walls are part of the design: without them, several cross-room jumps would be in range (see "What I checked").
- **Readable block tops.** Use a 32 u grid texture on top and a contrasting edge stripe. In first person, players judge distance by counting tiles.
- **Start and end.** A timer starts on the start pad and stops on the end pad. The end pad is lit and should be visible from the start room through a window or slot.

---

## Course 1: Easy (tier 1, "Very easy")

**Concept:** learn to jump. Wide blocks, short gaps, small rises, and a checkpoint every 3–4 jumps. The only ladder is a safe 96 u climb.
**Dials:** hardest jump 50% (120 u flat). No two hard jumps in a row. No timing. About 10 jumps, roughly 30–45 s for a clean run.

**Route** (gap / rise in u, ⟂ = turn on a checkpoint pad):
```
Room 1 (east)   S →64→ A1 →96,+16→ A2 →80,+24→ [CP1] ⟂
Room 2 (north)  CP1 →112→ A4 →96,+24→ A5 →64,−32→ A6 →100→ [CP2] ⟂
Room 3 (west)   CP2 ⇡ladder 96⇡ BAL →120→ A8 →80,+16→ END
```
**Plan view** (north is up):
```
 END ← A8 ← BAL ⇡ CP2
                   ↑
                   A6
                   ↑
                   A5      Room 2
                   ↑
                   A4
                   ↑
 S → A1 → A2 →  CP1        Room 1
```

| Block | Top size | X | Y | Z | Role / note |
|---|---|---|---|---|---|
| S | 256x256 | 0 | 0 | 64 | start pad, checkpoint |
| A1 | 128x128 | 256 | 0 | 64 | |
| A2 | 128x128 | 480 | 0 | 80 | |
| CP1 | 192x192 | 720 | 0 | 104 | checkpoint, doorway |
| A4 | 128x128 | 720 | 272 | 104 | |
| A5 | 128x128 | 720 | 496 | 128 | |
| A6 | 128x128 | 720 | 688 | 96 | |
| CP2 | 192x192 | 720 | 948 | 96 | checkpoint, doorway, ladder base |
| BAL | 192x128 | 528 | 948 | 192 | ladder top (rest) |
| A8 | 128x128 | 248 | 948 | 192 | |
| END | 256x256 | −24 | 948 | 208 | end pad + timer |

X/Y/Z = centre of the block's top, Z up.

| # | Jump | Move | Gap | Rise | Use | Miss → |
|---|---|---|---|---|---|---|
| 1 | S → A1 | jump | 64 | 0 | 27% | tp S |
| 2 | A1 → A2 | jump | 96 | +16 | 43% | tp S |
| 3 | A2 → CP1 | jump | 80 | +24 | 43% | tp S |
| 4 | CP1 → A4 | jump | 112 | 0 | 47% | tp CP1 |
| 5 | A4 → A5 | jump | 96 | +24 | 46% | tp CP1 |
| 6 | A5 → A6 | jump | 64 | −32 | 24% | tp CP1 |
| 7 | A6 → CP2 | jump | 100 | 0 | 42% | tp CP1 |
| 8 | CP2 → BAL | ladder | 0 | +96 | – | – |
| 9 | BAL → A8 | jump | 120 | 0 | 50% | tp CP2 |
| 10 | A8 → END | jump | 80 | +16 | 36% | tp CP2 |

Checked by script: completable, every jump at or below 50%, no skips, no blind jumps, a miss replays at most 3 jumps; estimated tier 1 (Very easy). No crouch-jump is needed anywhere, on purpose.

---

## Course 2: Medium (tier 3, "Medium")

**Concept:** climb the pipeworks. It adds the two techniques Easy left out:
- **Crouch-jumps**, taught on a three-step staircase in the first room.
- **Ladders that lead into jumps.**

There are also two gentle crumbling blocks.

**Dials:** hardest jump 80% (192 u flat). Never two jumps above 75% in a row. Two timed blocks that fall 2 s after you touch them. About 12 jumps, roughly 60 s clean.

**Teaching staircase (Room 1).** The first step is a 40 u rise a plain jump handles. The second step is 62 u with the pipe band: a plain jump visibly falls short (111% of jump height) and a crouch-jump clears it easily. The third step repeats it onto the checkpoint. A miss costs about 5 s.

**Route:**
```
Room 1 (east)   S →48,+40→ B1 →cj 32,+62→ B2 →cj 64,+60→ [CP1] ⟂
Room 2 (north)  CP1 ⇡ladder 192⇡ L1 →160→ B4 →176,−32→ B5 →cj 48,+60→ B6 →184→ [CP2] ⟂
Room 3 (east)   CP2 →128→ C1* →144,+16→ C2* →160→ B8 ⇡ladder 256⇡ B9 →192→ B10 →cj 40,+62→ END
                (* crumbles 2 s after touch)
```
**Plan view:**
```
                CP2 → C1* → C2* → B8⇡B9 → B10 → END     Room 3
                 ↑
                 B6
                 ↑
                 B5          Room 2
                 ↑
                 B4
                 ↑
                 L1 (ladder top)
                 ⇡
 S → B1 → B2 → CP1                                      Room 1
```
**Section (heights, Z):** S 64 → B1 104 → B2 166 → CP1 226 ⇡ L1 418 → B4 418 → B5 386 → B6 446 → CP2 446 → C1 446 → C2 462 → B8 462 ⇡ B9 718 → B10 718 → END 780.

| Block | Top size | X | Y | Z | Role / note |
|---|---|---|---|---|---|
| S | 256x256 | 0 | 0 | 64 | start pad, checkpoint |
| B1 | 128x128 | 240 | 0 | 104 | step 1: plain jump works |
| B2 | 128x128 | 400 | 0 | 166 | step 2: pipe band, crouch-jump |
| CP1 | 192x192 | 624 | 0 | 226 | step 3, checkpoint, doorway, ladder base |
| L1 | 128x128 | 624 | 160 | 418 | ladder top |
| B4 | 128x128 | 624 | 448 | 418 | |
| B5 | 128x128 | 624 | 752 | 386 | |
| B6 | 128x128 | 624 | 928 | 446 | pipe band |
| CP2 | 192x192 | 624 | 1272 | 446 | checkpoint, doorway |
| C1 | 128x128 | 912 | 1272 | 446 | crumbles 2 s after touch |
| C2 | 128x128 | 1184 | 1272 | 462 | crumbles 2 s after touch |
| B8 | 128x128 | 1472 | 1272 | 462 | ladder base |
| B9 | 128x128 | 1600 | 1272 | 718 | ladder top |
| B10 | 128x128 | 1920 | 1272 | 718 | |
| END | 256x256 | 2152 | 1272 | 780 | pipe band, end pad |

| # | Jump | Move | Gap | Rise | Use | Miss → | Note |
|---|---|---|---|---|---|---|---|
| 1 | S → B1 | jump | 48 | +40 | 71% | tp S | plain jump step |
| 2 | B1 → B2 | crouch-jump | 32 | +62 | 22% | tp S | first crouch-jump: easy distance, cheap miss |
| 3 | B2 → CP1 | crouch-jump | 64 | +60 | 42% | tp S | |
| 4 | CP1 → L1 | ladder | 0 | +192 | – | – | |
| 5 | L1 → B4 | jump | 160 | 0 | 67% | tp CP1 | |
| 6 | B4 → B5 | jump | 176 | −32 | 65% | tp CP1 | |
| 7 | B5 → B6 | crouch-jump | 48 | +60 | 31% | tp CP1 | |
| 8 | B6 → CP2 | jump | 184 | 0 | 77% | tp CP1 | |
| 9 | CP2 → C1 | jump | 128 | 0 | 53% | tp CP2 | |
| 10 | C1 → C2 | jump | 144 | +16 | 65% | tp CP2 | leave within 2 s |
| 11 | C2 → B8 | jump | 160 | 0 | 67% | tp CP2 | leave within 2 s |
| 12 | B8 → B9 | ladder | 0 | +256 | – | – | |
| 13 | B9 → B10 | jump | 192 | 0 | 80% | tp CP2 | hardest jump |
| 14 | B10 → END | crouch-jump | 40 | +62 | 27% | tp CP2 | |

Checked by script: completable, can't be finished without crouch-jumps, and the first crouch-jump is easy with a cheap miss. Hardest jump 80%, never two jumps above 75% in a row, no skips, a miss replays at most 5 jumps; estimated tier 3 (Medium).

---

## Course 3: Hard (tier 5, "Hard")

**Concept:** no free jumps. Each room is five back-to-back demanding jumps on small blocks, mixing long jumps, crouch-jumps and crumbling blocks. You can't stop to line up the next jump.

**Dials:**
- **Jumps:** the hardest is 90% (216 u flat), and 9 of the 14 jumps are above 75%.
- **Blocks:** 64–96 u tops, so 2–3 player widths.
- **Timing:** four blocks crumble 0.8 s after you touch them.
- **Checkpoints and length:** a checkpoint only every 5 jumps. About 14 jumps, roughly 45–60 s clean, but many attempts.

**Why the gaps stop at 90%.** KZ-style tiers get harder through chaining, timing and smaller landings, not by making every gap wider. Jumps at 95–100% of your stated maximum would feel random until you know your reliable distance. Once you've measured it, you can push one or two signature jumps to about 95%.

**Route:**
```
Room 1 (east)   S →200→ H1 →176,+32→ H2 →cj 64,+60→ H3 →216→ H4 →208,−48→ [CP1] ⟂
Room 2 (north)  CP1 ⇡ladder 224⇡ L2 →192→ K1* →184,+16→ K2* →200,−32→ K3 →cj 48,+60→ K4 →208→ [CP2] ⟂
Room 3 (east)   CP2 →216→ F1* →176,+32→ F2* →cj 96,+60→ F3 →200→ F4 →168,−48→ END
                (* crumbles 0.8 s after touch)
```
**Plan view:** the same L-plus-east shape as Medium, but the blocks are smaller and farther apart.
```
                         CP2 → F1* → F2* → F3 → F4 → END   Room 3
                          ↑
                          K4
                          ↑
                          K3
                          ↑
                          K2*        Room 2
                          ↑
                          K1*
                          ↑
                          L2 (ladder top)
                          ⇡
 S → H1 → H2 → H3 → H4 → CP1                               Room 1
```
**Section (Z):** S 64 → H1 64 → H2 96 → H3 156 → H4 156 → CP1 108 ⇡ L2 332 → K1 332 → K2 348 → K3 316 → K4 376 → CP2 376 → F1 376 → F2 408 → F3 468 → F4 468 → END 420.

| Block | Top size | X | Y | Z | Role / note |
|---|---|---|---|---|---|
| S | 256x256 | 0 | 0 | 64 | start pad, checkpoint |
| H1 | 96x96 | 376 | 0 | 64 | |
| H2 | 96x96 | 648 | 0 | 96 | |
| H3 | 96x96 | 808 | 0 | 156 | pipe band |
| H4 | 64x96 | 1104 | 0 | 156 | narrow |
| CP1 | 192x192 | 1440 | 0 | 108 | checkpoint, doorway, ladder base |
| L2 | 128x128 | 1440 | 160 | 332 | ladder top (deep enough to get up to speed) |
| K1 | 96x96 | 1440 | 464 | 332 | crumbles 0.8 s after touch |
| K2 | 96x96 | 1440 | 744 | 348 | crumbles 0.8 s after touch |
| K3 | 96x96 | 1440 | 1040 | 316 | |
| K4 | 96x96 | 1440 | 1184 | 376 | pipe band |
| CP2 | 192x192 | 1440 | 1536 | 376 | checkpoint, doorway |
| F1 | 96x64 | 1800 | 1536 | 376 | crumbles 0.8 s after touch |
| F2 | 96x64 | 2072 | 1536 | 408 | crumbles 0.8 s after touch |
| F3 | 96x96 | 2264 | 1536 | 468 | pipe band |
| F4 | 64x64 | 2544 | 1536 | 468 | smallest block |
| END | 256x256 | 2872 | 1536 | 420 | end pad, a drop onto it |

| # | Jump | Move | Gap | Rise | Use | Miss → | Note |
|---|---|---|---|---|---|---|---|
| 1 | S → H1 | jump | 200 | 0 | 83% | tp S | |
| 2 | H1 → H2 | jump | 176 | +32 | 89% | tp S | |
| 3 | H2 → H3 | crouch-jump | 64 | +60 | 42% | tp S | |
| 4 | H3 → H4 | jump | 216 | 0 | 90% | tp S | hardest, narrow landing |
| 5 | H4 → CP1 | jump | 208 | −48 | 73% | tp S | |
| 6 | CP1 → L2 | ladder | 0 | +224 | – | – | |
| 7 | L2 → K1 | jump | 192 | 0 | 80% | tp CP1 | |
| 8 | K1 → K2 | jump | 184 | +16 | 83% | tp CP1 | leave within 0.8 s |
| 9 | K2 → K3 | jump | 200 | −32 | 74% | tp CP1 | leave within 0.8 s |
| 10 | K3 → K4 | crouch-jump | 48 | +60 | 31% | tp CP1 | |
| 11 | K4 → CP2 | jump | 208 | 0 | 87% | tp CP1 | |
| 12 | CP2 → F1 | jump | 216 | 0 | 90% | tp CP2 | hardest |
| 13 | F1 → F2 | jump | 176 | +32 | 89% | tp CP2 | leave within 0.8 s |
| 14 | F2 → F3 | crouch-jump | 96 | +60 | 63% | tp CP2 | leave within 0.8 s; long crouch-jump from a crumbling block |
| 15 | F3 → F4 | jump | 200 | 0 | 83% | tp CP2 | onto a 64×64 block |
| 16 | F4 → END | jump | 168 | −48 | 59% | tp CP2 | |

Checked by script: completable, crouch-jumps required, hardest jump 90%. No skips once the room walls are in. A miss replays at most 5 jumps, and never 3 hard ones before another hard one. Estimated tier 5 (Hard), driven by the 90% jumps plus the sub-second crumbling blocks.

---

## How the three differ

| Dial | Easy (T1) | Medium (T3) | Hard (T5) |
|---|---|---|---|
| Hardest jump | 50% (120 u) | 80% (192 u) | 90% (216 u) |
| Typical jump | 25–50% | 55–80% | 75–90%, none below about 60% except crouch-jumps |
| Techniques | run + jump; one safe ladder | + crouch-jump (taught on a staircase), ladders that lead into jumps | everything mixed in every room, crouch-jumps off crumbling blocks |
| Block tops | 128–256 u (4–8 player widths) | 128 u (4 widths) | 64–96 u (2–3 widths) |
| Hard jumps in a row | none | never 2 above 75% in a row | 5-jump runs with no easy jump to rest on |
| Timing | none | 2 crumbling blocks, 2 s | 4 crumbling blocks, 0.8 s (no stopping to line up) |
| Checkpoints | every 3–4 jumps | every 4–5 jumps | every 5 jumps, all of them hard |
| Miss cost | about 5–10 s | about 10–15 s | about 15–20 s, and the chance of failing again on the way back |
| Clean run | about 30–45 s | about 60 s | about 45–60 s, after many attempts |

The main point: **Hard isn't Easy with wider gaps.** It turns several dials at once:
- jumps closer to the limit;
- smaller landings;
- more demanding jumps back to back;
- forced timing;
- crouch-jumps combined with distance.

This mirrors how real KZ tiers work. Medium sits in between: one new technique, taught safely, then tested, with plenty of rest.

## Build and test notes

- **Test the kit first.** Build the gap-ladder room and confirm that 216 u flat and 176 u with a +32 rise are makeable about 9 times in 10. If they aren't, shrink Hard's gaps proportionally; Easy and Medium have plenty of margin.
- **Run-up.** Every jump after a ladder starts from a 128 u-deep top, so there's room to reach full speed. Check that your acceleration gets there in under about 64 u. If it doesn't, deepen L1, B9 and L2.
- **Crumbling blocks.** They come back about 3 s after falling. A miss teleports the player to the checkpoint, so a fallen block never strands anyone.
- **PRO / TP split (optional).** Count runs without teleports separately from runs with checkpoints, as KZ does. Hard becomes a real challenge in PRO without changing any geometry.
- **Replay value.** Add one optional bonus block per course. For example, in Medium put a coin on a 96 × 96 ledge off B4 at about 85%, beside the route, so it never blocks the finish. Re-check any you add for skips.
- **Playtest targets** (hypotheses to check):
  - a first-time player finishes Easy in under 3 minutes with 5 or fewer teleports;
  - Medium's first crouch-jump (B1 → B2) is cleared within 3 tries;
  - on Hard, deaths should spread across jumps 1, 4, 12 and 15 rather than one jump taking most of them. If one jump dominates, it's an outlier: ease it a few units.

### What I checked and what I didn't

I checked each course with a jump-reach checker on the tables above. All three pass, with estimated tiers 1, 3 and 5.

The checker found two layout problems in early drafts, and both are fixed above:
- **Two skips that the room walls now block.** In Easy, A2 could reach A4 directly with a crouch-jump (89%), and in Hard, blocks in Rooms 2 and 3 were within crouch-jump range of each other. This is why the room walls are needed.
- **One unfair miss in Hard.** A miss on the last jump would have replayed three hard jumps, so the final jump was eased to 59%.

Not modelled: speed lost on landing, air strafing, your exact crouch-jump timing, ladder dismount feel, and whether the gate look and edge stripes read in your art style. The test room and playtests cover those.
