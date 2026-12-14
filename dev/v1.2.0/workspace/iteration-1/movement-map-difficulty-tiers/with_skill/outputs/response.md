# Three climb courses: easy, medium, hard

All three are built from your numbers: a 240u flat running jump, 56u of rise, +9u for a crouch-jump (65u), and a 32u-wide player. Each one has its own idea so it plays differently, and each is harder than the one before because **several dials move at once**, not because the gaps get wider. The medium and hard courses have the same hardest jump (79%). The hard course is harder because the jumps come in long unbroken chains, the landings are half the size, crouch-jumps are mixed into every section, and some boards are timed.

| Course | Idea | Signature moment |
|---|---|---|
| **Easy: `kz_watertower`** (tier 1) | You spiral up the scaffolding around a water tower. The tank is overhead the whole time, so you always know where the finish is. Ladders do the climbing and jumps are stepping stones. | "The last ladder goes up through the ring walkway and you come out on the tank roof with the whole yard below you." |
| **Medium: `kz_organ`** (tier 3) | You climb a giant pipe organ. **A brass collar on a pipe means it is 60u up, so you have to crouch-jump.** A short gym teaches this before the course uses it. | "The third pipe had a brass collar and my jump just bonked off it. Then I ducked and made it." |
| **Hard: `kz_twin_cranes`** (tier 5) | Two scaffold towers face each other across a gap. You climb one, **leap down across the gap to the other**, climb that, then leap back. You go down to go up: you give up 96u of height for the extra reach of a downward jump. | "The 248u leap off tower B's deck onto a boom tip 48u wide, with the start pad 350u below." |

## How the three differ

| Dial | Easy (T1) | Medium (T3) | Hard (T5) |
|---|---|---|---|
| Hardest required jump | **47%** of the move (104u at +16) | **79%** (184u flat; crouch-jump 120u at +60) | **79%** (190u flat; crouch-jump 120u at +60; 250u leaps at −96) |
| Typical gap | 80–104u | 144–184u | 172–190u flat, 116–120u crouch-jumps, ~250u leaps |
| Landing tops | 128–256u (4–8 × player width) | 96–128u (3–4 ×) | **48–64u (1.5–2 ×)** |
| Techniques | run + jump, ladders | + crouch-jump (taught in a gym), one downward leap | crouch-jump on half the jumps, downward leaps across a void, timed sinking boards, ladder |
| Height per jump | ≤ +24u; the ladders provide the height | up to +60u | +60u on every other jump |
| Hard jumps (> 75%) in a row | 0 | at most 3 | **6** (final stage) |
| Jumps between checkpoints | 2–4, all easy | 4–5 | 5–6, nearly all hard |
| Timing | none | none | 3 sinking boards, 1.2 s each |
| Cost of a miss | ≤ 3 easy jumps (~5 s) | ≤ 4 jumps (~10 s) | ≤ 5 hard jumps (~12–15 s) |
| Optional faster line | none (timer only) | 87% shortcut leap | 90% expert leap |
| Total climb | 744u | 492u | 548u |

The plain-jump rises in all three maps stop at +44u, and every crouch-jump rise is exactly +60u. Nothing sits between 45u and 59u, so players never have to guess whether a block needs a crouch-jump. In the medium and hard maps the brass collar is the only signal.

---

## Shared kit (your numbers; units = Hammer units)

| Move | Flat distance | Max rise | Reach at that rise* |
|---|---|---|---|
| jump | 240 | 56 | +16: 221 · +32: 199 · +44: 166 · −64: 296 · −96: 318 |
| crouch-jump (cj) | 240 | 65 | +60: 153 |
| ladder | any height, no gap | | |

*Reach at rise h = 120 × (1 + √(1 − h/H)): a jump up reaches less and a jump down reaches more. All the percentages below use this.

- **Misses:** in all three maps the floor under each stage is a teleport trigger that sends you back to that stage's checkpoint, facing forward. Nobody walks back and nobody takes fall damage.
- **Coordinates:** X is east, Y is north, Z is up; each value is the centre of a landing's top. Gaps are measured edge to edge.

---

## Easy: `kz_watertower` (tier 1, Very easy)

Four stages go anticlockwise around the tower. Each stage is 3–4 wide hops followed by a ladder, and every ladder top has a 128u step-off. Expect a first run of about 60–90 s.

| # | Jump | Move | Gap | Rise | % of move | Landing (size; X, Y, Z) | Notes |
|---|---|---|---|---|---|---|---|
| 0 | start S | | | | | 256x256; -640, -640, 0 | start pad; tank visible overhead |
| 1 | S → A1 | jump | 64 | +16 | 29% | 128x128; -384, -640, 16 | crate |
| 2 | A1 → A2 | jump | 96 | +16 | 43% | 128x128; -160, -608, 32 | crate |
| 3 | A2 → A3 | jump | 96 | +16 | 43% | 128x128; 64, -640, 48 | crate |
| 4 | A3 → CP1 (checkpoint) | jump | 96 | +16 | 43% | 256x256; 352, -640, 64 | pump house roof |
| 5 | CP1 → B0 | ladder | 0 | +160 | - | 128x192; 352, -416, 224 | scaffold landing (ladder 1) |
| 6 | B0 → B1 | jump | 96 | +0 | 40% | 128x128; 352, -160, 224 | scaffold board |
| 7 | B1 → B2 | jump | 104 | +16 | 47% | 128x128; 320, 72, 240 | scaffold board |
| 8 | B2 → B3 | jump | 80 | +24 | 43% | 128x128; 352, 280, 264 | scaffold board, +24 step |
| 9 | B3 → CP2 (checkpoint) | jump | 96 | +0 | 40% | 256x256; 352, 568, 264 | leg platform NE |
| 10 | CP2 → C0 | ladder | 0 | +160 | - | 192x128; 128, 568, 424 | catwalk end (ladder 2) |
| 11 | C0 → C1 | jump | 96 | +16 | 43% | 128x128; -128, 568, 440 | pipe bracket |
| 12 | C1 → C2 | jump | 104 | +0 | 43% | 128x128; -360, 600, 440 | pipe bracket |
| 13 | C2 → C3 | jump | 96 | +16 | 43% | 128x128; -584, 568, 456 | pipe bracket |
| 14 | C3 → CP3 (checkpoint) | jump | 96 | +16 | 43% | 256x256; -872, 568, 472 | leg platform NW |
| 15 | CP3 → D1 | jump | 96 | +16 | 43% | 128x128; -872, 280, 488 | gantry |
| 16 | D1 → D2 | jump | 104 | +16 | 47% | 128x128; -872, 48, 504 | gantry |
| 17 | D2 → RING (rest) | ladder | 0 | +176 | - | 256x128; -680, 48, 680 | tank ring walkway (ladder 3) |
| 18 | RING → GOAL | ladder | 0 | +64 | - | 256x256; -424, 48, 744 | tank roof, end timer (ladder 4) |

```
Plan (label = landing centre; 1 col = 48u east, 1 row = 96u north)    Section (route order; 1 row = 64u)
CP3   C3   C2   C1   C0   CP2                                         704 |                          GOAL
                                                                      640 |                        RING
                                                                      448 |                C3 CP3 D1 D2
D1                        B3                                          384 |       C0 C1 C2
                                                                      256 |    B3 CP2
                                                                      192 | B0 B1 B2
D2  RING GOAL            B2                                            64 | CP1
                          B1                                            0 | S A1 A2 A3

                          B0

     S    A1   A2   A3    CP1
```
The tank sits over D2/RING/GOAL, roughly in the middle of the loop, so it is in view from every stage.

## Medium: `kz_organ` (tier 3, Medium)

| Stage | What it does |
|---|---|
| Gym (G1–G3) | A staircase of pipes: +32 is easy, +44 is a tight plain jump, then +60 with the first brass collar, where only a crouch-jump works. This is the place to learn the crouch-jump, and a miss costs 3 s. |
| Keyboard (K1–K4) | Flat distance on keys 96u deep, zigzagging 48u side to side. The gaps grow 144 → 160 → 176. |
| Pipe rank (P1–P4) | Collared pipes and plain pipes alternate: crouch-jump, jump, crouch-jump, jump. |
| Swell box and tower pipes (W1–GOAL) | A ladder up the organ case, a leap down to the tower pipes, then a final chain of 3 hard jumps. |

| # | Jump | Move | Gap | Rise | % of move | Landing (size; X, Y, Z) | Notes |
|---|---|---|---|---|---|---|---|
| 0 | start S | | | | | 256x256; 0, 0, 0 | start pad facing the organ |
| 1 | S → G1 | jump | 96 | +32 | 57% | 96x128; 272, 0, 32 | plain pipe +32 |
| 2 | G1 → G2 | jump | 64 | +44 | 79% | 96x128; 432, 0, 76 | plain pipe +44: plain jump still clears |
| 3 | G2 → G3 | cj | 64 | +60 | 42% | 96x128; 592, 0, 136 | brass collar: +60, crouch-jump only |
| 4 | G3 → CP1 (checkpoint) | jump | 96 | +0 | 40% | 256x256; 864, 0, 136 | console bench |
| 5 | CP1 → K1 | jump | 144 | +0 | 60% | 128x96; 864, 320, 136 | manual key |
| 6 | K1 → K2 | jump | 160 | +0 | 67% | 128x96; 912, 576, 136 | manual key |
| 7 | K2 → K3 | jump | 176 | +0 | 73% | 128x96; 864, 848, 136 | manual key |
| 8 | K3 → K4 | jump | 150 | +16 | 68% | 128x96; 864, 1094, 152 | manual key, +16 |
| 9 | K4 → CP2 (checkpoint) | jump | 120 | +0 | 50% | 256x256; 864, 1390, 152 | music desk |
| 10 | CP2 → P1 | cj | 96 | +60 | 63% | 96x96; 864, 1662, 212 | collared pipe |
| 11 | P1 → P2 | jump | 150 | +32 | 76% | 96x96; 896, 1908, 244 | plain pipe +32 |
| 12 | P2 → P3 | cj | 112 | +60 | 73% | 96x96; 896, 2116, 304 | collared pipe |
| 13 | P3 → P4 | jump | 160 | +0 | 67% | 96x96; 864, 2372, 304 | pipe |
| 14 | P4 → CP3 (checkpoint) | jump | 96 | +0 | 40% | 192x256; 864, 2644, 304 | pipe shade |
| 15 | CP3 → L1 | ladder | 0 | +192 | - | 128x256; 704, 2644, 496 | swell box roof (ladder up the case) |
| 16 | L1 → W1 | jump | 210 | -64 | 71% | 128x128; 366, 2644, 432 | downward leap onto the tower pipes |
| 17 | W1 → W2 | jump | 184 | +0 | 77% | 96x128; 366, 2332, 432 | pipe |
| 18 | W2 → W3 | cj | 120 | +60 | 78% | 96x96; 366, 2100, 492 | collared pipe |
| 19 | W3 → GOAL | jump | 184 | +0 | 77% | 256x256; 366, 1740, 492 | great pipe top, end timer |
| opt | L1 → W2 | jump | 256 | -64 | 87% | 96x128; 366, 2332, 432 | optional shortcut: skips W1 |

```
Plan (1 col = 48u, 1 row = 96u)          Section (route order; 1 row = 64u)
        W1     L1 CP3                    448 |                                L1    W3 GOAL
                                         384 |                                   W1 W2
        W2        P4                     256 |                      P3 P4 CP3
                                         192 |                P1 P2
        W3         P3                    128 |    G3 CP1 K1 K2 K3 K4 CP2
                   P2                     64 |  G2
        GOAL                               0 | S G1
                  P1
                  CP2
                  K4
                  K3
                   K2
                  K1

S     G1 G2 G3    CP1
```
(Some empty rows are removed from the plan above; the coordinates in the table are exact.) The route goes up the keyboard on the east side, through the pipe rank, up the case at the north end, and back south down the tower pipes to the great pipe. That pipe stands west of the keyboard and can be seen from the start pad.

## Hard: `kz_twin_cranes` (tier 5, Hard)

| Stage | What it does |
|---|---|
| 1. Tower A face (A1–A5) | Five hard jumps on 64u scaffold ledges: crouch-jump, jump, crouch-jump, crouch-jump, then a 190u jump onto a 48u pipe end. |
| 2. Across to tower B (B1–B7) | A 250u leap down 96u across the gap, then three **sinking boards** (they drop 1.2 s after you touch them). Then a ladder up and a collared crouch-jump. |
| 3. Back to tower A's boom (C1–GOAL) | A 248u leap down onto a boom tip 48u wide, then **six hard jumps with no rest**, ending with a crouch-jump onto the crane cab roof. |

| # | Jump | Move | Gap | Rise | % of move | Landing (size; X, Y, Z) | Notes |
|---|---|---|---|---|---|---|---|
| 0 | start S | | | | | 256x256; 0, 0, 0 | start pad at the foot of tower A |
| 1 | S → A1 | cj | 116 | +60 | 76% | 64x64; 0, 276, 60 | scaffold ledge |
| 2 | A1 → A2 | jump | 188 | +0 | 78% | 64x64; 48, 528, 60 | scaffold ledge |
| 3 | A2 → A3 | cj | 118 | +60 | 77% | 64x64; 48, 710, 120 | scaffold ledge |
| 4 | A3 → A4 | cj | 120 | +60 | 78% | 64x64; 0, 894, 180 | scaffold ledge |
| 5 | A4 → A5 | jump | 190 | +0 | 79% | 48x64; 0, 1148, 180 | pipe end, 48 wide |
| 6 | A5 → CP1 (checkpoint) | jump | 120 | +32 | 60% | 192x192; 0, 1396, 212 | tower A deck |
| 7 | CP1 → B1 | jump | 250 | -96 | 79% | 64x96; 378, 1396, 116 | tower B beam, 96 lower |
| 8 | B1 → B2 | jump | 188 | +0 | 78% | 64x64; 378, 1128, 116 | sinking board; 1.2 s window |
| 9 | B2 → B3 | jump | 190 | +0 | 79% | 64x64; 410, 874, 116 | sinking board; 1.2 s window |
| 10 | B3 → B4 | jump | 172 | +16 | 78% | 64x64; 378, 638, 132 | sinking board; 1.2 s window |
| 11 | B4 → B5 | jump | 100 | +0 | 42% | 128x128; 378, 442, 132 | ladder foot |
| 12 | B5 → B6 | ladder | 0 | +256 | - | 128x96; 378, 330, 388 | top of ladder |
| 13 | B6 → B7 | cj | 120 | +60 | 78% | 64x64; 378, 130, 448 | collared ledge |
| 14 | B7 → CP2 (checkpoint) | jump | 160 | +0 | 67% | 192x192; 378, -158, 448 | tower B deck |
| 15 | CP2 → C1 | jump | 248 | -96 | 78% | 96x48; -14, -158, 352 | tower A boom tip, 48 wide |
| 16 | C1 → C2 | cj | 120 | +60 | 78% | 64x64; -214, -158, 412 | collared ledge |
| 17 | C2 → C3 | jump | 190 | +0 | 79% | 64x64; -468, -206, 412 | ledge |
| 18 | C3 → C4 | cj | 118 | +60 | 77% | 64x48; -650, -206, 472 | collared pipe, 48 wide |
| 19 | C4 → C5 | jump | 172 | +16 | 78% | 64x64; -650, 22, 488 | jib ledge, +16 |
| 20 | C5 → GOAL | cj | 120 | +60 | 78% | 192x192; -650, 270, 548 | crane cab roof, end timer |
| opt | CP1 → B2 | jump | 287 | -96 | 90% | 64x64; 378, 1128, 116 | optional expert line: skips the beam |

```
Plan (1 col = 48u, 1 row = 96u)          Section (route order; 1 row = 64u)
              CP1    B1                  512 |                                                GOAL
                                         448 |                         B7 CP2         C4 C5
              A5     B2                  384 |                       B6         C2 C3
              A4      B3                 320 |                               C1
               A3                        192 |             CP1
                     B4                  128 |       A4 A5             B4 B5
               A2                         64 |    A3       B1 B2 B3
                     B5                    0 | S A1 A2
                     B6
GOAL          A1
                     B7
C5
              S
         C2  C1      CP2
C4  C3
```
**Required geometry:** put debris netting (a visible mesh with a player clip behind it) on tower A's east face, from the ground up to 300u, along the whole climb up to the CP1 deck. Without it, the sinking boards on tower B are 230–370u from the A ledges and look reachable, and players will waste attempts trying. The crane cab (the goal) can be seen from the start pad and from the CP1 deck.

---

## Build notes that make the numbers work

- **Brass collar = crouch-jump.** Use the same band (say 8u of brass, 4u below the top) on every +60 landing in the medium and hard maps, and on nothing else. On the first collar (G3), add one in-world hint, such as a small plaque with a duck icon. Remember that the crouch-jump only clears 65u, so never build a collar above +60.
- **Landing tops:** give every jumpable top a 16u grid texture and a light edge stripe. The hard map's 48–64u tops in first person depend on this. Ledges that are only decoration get a different material, so nothing looks like a route that isn't.
- **Sinking boards (hard B2–B4):** rust-red plates that wobble and creak on touch, drop 1.2 s later, and reset after 3 s. The first one comes straight after the safe beam B1, so it is learned at a checkpoint. Because the window is 1.2 s, keeping your momentum is enough; you don't need frame timing.
- **Ladders:** at least 64u wide, with a flush top step-off onto a landing at least 96u deep. No route needs a jump off a ladder.
- **Checkpoints:** 192–256u pads. Respawn facing the next jump.
- **Calibrate first.** 240u is your *maximum* jump, and these percentages treat it as reliable. Build a gap ladder in a test room: gaps at 50/75/90/100/110% flat, plus +44 and +60 steps. If testers only make about 230u nine times in ten, the hard map's 190u gaps become about 83%, which is a tier higher. In that case shorten the hard gaps by about 8u.

## Expected trouble spots (playtest these first)

1. **Easy:** new players should finish in under 3 minutes with 3 or fewer falls. Watch the ladder dismounts, not the jumps.
2. **Medium, G3:** players should discover the crouch-jump within 3 tries, guided only by the collar and the plaque. If they don't, make the plaque more obvious; keep the jump the same.
3. **Medium, K2→K3 (73%) and the final chain:** these are the first real fall spots. Aim for about 2 falls each.
4. **Hard, B2:** deaths on the first sinking board should come from timing, not surprise. If players are surprised, start the wobble earlier.
5. **Hard, stage 3** (6 hard jumps, 12–15 s replay) is the intended wall. If the median is more than about 25 attempts, add a checkpoint at C3. That drops the map to about tier 4.
6. **Optional lines:** check whether good players find and use the 87% shortcut in the medium map and the 90% line in the hard map. They are the speedrun hooks.

## Checks

- **Easy:** checked by script (`jump_links.py`). It passes, every jump is 47% or less, and the estimated tier is 1 (Very easy).
- **Medium:** checked by script. It passes, the hardest jump is 79%, there are at most 3 hard jumps in a row, and the estimated tier is 3 (Medium). The teaching test passes: the finish can't be reached without a crouch-jump, and the first one is easy, with a cheap miss.
- **Hard:** checked by script. It passes, the hardest required jump is 79%, there are 6 hard jumps in a row, and misses replay up to 5 hard jumps. The estimated tier is 5 (Hard). The checker's replay-cost warnings are the intended difficulty dial.
- **Skips:** on the first drafts, the script found real skips. Stage 4 of the easy map cut across stage 3; in the medium map a leap skipped W1 (now the listed 87% shortcut); in the hard map the A ledges reached tower B, and the deck reached the second board (now the listed 90% line). All of these were fixed or turned into deliberate shortcuts. The skip warnings it still gives are for pairs 380–1,560u apart that are also higher than any jump (+60 to +84u). I checked the gaps from the coordinates; none of them can be made, and they won't look makeable.
- **Not modelled:** exact sightlines (I assumed open air), camera feel, ladder handling, how the sinking board timing feels, and strafe or bunny-hop gains. If your game has any air-strafe acceleration, re-measure the jump before building.
- **Assumption:** fall-damage thresholds (210u hurts, 655u kills, CS defaults) are only relevant if you replace the teleport floors.
