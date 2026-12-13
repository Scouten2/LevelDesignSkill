# The Counterweight: a lift detour that goes below the castle

**The idea:** the lift has a counterweight in its own well beside the car, behind an iron grille, and it always moves the opposite way to the car. Halfway up, the player steps off onto a small brakeman's gallery. They pull its lever to send the empty car back down, and as the car sinks the counterweight rises to meet them. They ride the counterweight 30 m down, past the bottom of the shaft, into a sealed cistern under the lower landing. That's where the reward is.

**Signature moment** (what players will tell a friend): *"I jumped off the lift, sent it away, rode the counterweight down, and watched the empty lift pass me going up."*

**How it's promised before it's found:**
- On every ride, the counterweight passes you through the grille at the 10 m mark.
- While you wait for the lift, an iron grate at your feet shows a lit room 10 m below with something glinting in it.

It's the classic Elden Ring lift step-off, with one twist: the lift's own machinery carries you somewhere the car can never go. The reward is under where you started, not up in the shaft.

Runners-up I dropped:
- **Buttress traverse:** step out of a shaft window onto the outer wall. It's great for vertigo, but it's a generic ledge chain with lethal falls everywhere.
- **Third lift stop:** a hidden room whose winch adds a permanent third stop to the lift. The reward is weaker and it needs more lift logic.

---

## Assumptions (check these first)

| Value | Used | Why it matters |
|---|---|---|
| Main path direction | the lift goes **up** to the keep; you board it from the south | the gallery faces the way you look when you board |
| Player height | **1.8 m** (assumed) | sets the opening height. With Unity's default 2.0 m CharacterController, raise every opening and lintel by 0.2 m |
| Lift speed | **2.0 m/s**, 15 s for the full ride, 1 s start delay (assumed) | the step-off window is (opening height − 1.3 m) ÷ speed. At 3 m/s you need a 4.9 m opening to keep a 1.2 s window |
| Fall height | measured from the apex | |
| Moving platforms | your controller rides kinematic platforms (it already does for the lift) | the counterweight is just a second lift |

Coordinates are Unity-style: **X east, Y up, Z north**, in metres. The origin is the shaft's inside south-west corner at lower-landing floor level.

## Route at a glance

```mermaid
flowchart TD
  LB["Lower landing + grace<br/>F0, Y 0 · rest"] ==>|"⇅ lift 15 s (main path)"| TOP["Top landing · keep<br/>F30, Y 30"]
  LB -. "vista: floor grate" .- CEL
  LB -->|"⇅ lift, step off at Y 20 (1.25 s window)"| GAL["Brakeman's gallery<br/>Y 20 · tension 2"]
  GAL -->|"send-lever: car down, weight up, gate opens"| CW["Counterweight top<br/>Y 20"]
  GAL -->|"step back on the passing car (optional)"| TOP
  CW -->|"⇅ counterweight 30 m down, 15 s"| CEL["Cistern cellar · REWARD<br/>F-10, Y −10 · secret"]
  CEL -.->|"↑ spiral stair 10 m, trapdoor (one-way until unbolted)"| LB
  CEL -->|"⇅ chain: weight back up"| CW
```

The critical path (bold) is untouched. Every detour state has a way out: the gallery lever brings the car past again, the cellar chain sends the counterweight back up, and the trapdoor loops you back to the grace.

## The beats

1. **The promise (every ride, 5 s in).** At 10 m the counterweight sinks past the car behind the grille. Players learn it exists, that it carries a 2 × 2 m flat top with rails, and that it moves against the car.
2. **The goal (lower landing).** Put the lift's call lever on the edge of a 2 × 2 m floor grate. Warm brazier light rises through it from the cistern 10 m below, with a corpse holding a glinting item in the pool of light. Players stand here for up to 16 s every time they call the lift.
3. **The take-off cue (10.7 s into the upward ride).** The shaft walls are blank except for one 3 m gap in the north wall at Y 20. Behind it is a lantern (L) and a gallery with a lever (B) next to a barred gate into the counterweight well. This is the only irregularity in the shaft.
4. **The step-off.** Jump, walk or roll off the moving car onto the gallery.
   - The gap is 0.3 m. The rise is at most 0.7 m (70% of your jump height), and the deepest drop is 1.8 m (a free drop).
   - A mistimed try costs nothing. The car-to-wall gap (0.3 m) is narrower than the player (0.8 m), so you can't fall past the car; you just ride on and try again on the way back down.
5. **Reversal: you work the lift from outside.** Pull the send-lever and the car goes down without you. It passes the gallery 5 s later, which is a second chance to board if you lose your nerve. Through the bars, the counterweight climbs toward you. It stops flush at 16 s and the interlock gate swings open.
6. **The ride (signature).** Step on and pull the chain. The gate shuts, then the counterweight descends 30 m in 15 s. At 10 m the car you sent up passes you behind the grille, the reverse of the view from beat 1. You drop past the lower landing's floor into the dark.
7. **The reward.** The cellar gate opens into the cistern, under the grate you looked through. The reward is at the far end, at the grate's pool of light.
8. **The loop back.** A spiral stair climbs 10 m to a bolted trapdoor. Unbolt it and you come up 2 m from the grace, on the landing you've crossed a dozen times. After that the cellar is two-way and the trapdoor is a shortcut.

**Invariant to teach on the main path:** *a gate in this shaft opens only when something is flush with it, and it shuts before anything moves.* Give the main lift's landing gates at Y 0 and Y 30 the same barred look and the same behaviour. Players have used that rule twice before the counterweight gate opens for them, so they read it instantly. It's also what makes the detour safe: there's never an open hole into the counterweight well.

## Blockout spec

### Spaces and dimensions

| Element | Size / position | Derived from |
|---|---|---|
| Lift shaft | inside 4.0 × 4.0 m (X 0–4, Z 0–4); car stops at Y 0 and Y 30; pit to Y −1.5 | |
| Car | 3.4 × 3.4 m open platform with corner posts, no roof | 0.3 m gap to the walls < 0.8 m player width, so nobody falls between the car and the wall |
| Gallery opening | north wall, X 0.5–3.5 (3.0 m wide, 3.75 × player width); sill at Y 20, flush with the shaft face; clear height 3.8 m (lintel at Y 23.8) | (step-up 0.7 m + drop allowance 1.8 m) ÷ 2 m/s = **1.25 s window**; drop allowance = 3.8 − 1.8 player − 0.2 margin |
| Lintel underside | 45° chamfer on the shaft side, plus a push-out trigger volume | stops the rising car crushing a player who straddles car and sill |
| Brakeman's gallery | 7.0 × 3.5 m floor (X 0–7, Z 4.5–8) plus 0.5 m sills; ceiling 4.0 m; lantern L at (1, 7); send-lever B at (5.5, 7), facing the gate | 4 m deep along the jump (needs ≥ 2.4 m, 3 × width, for a jump into the screen) |
| Grille | X 4.0–4.5, full height of the shaft, iron frame, see-through; on a layer that doesn't block the camera | |
| Counterweight well | 2.5 × 2.5 m (X 4.5–7, Z 1.5–4); pit floor Y −13; pulley housing roof Y 24 | |
| Counterweight | 2.0 × 2.0 m top, 2 m tall block; 1.1 m rails on the east and west sides, open north and south; pull-chain hanging at its centre | top surface Y = **20 − car floor Y**, so it's at Y 20 when the car is at the bottom and at Y −10 when the car is at the top |
| Interlock gates | well north side at the gallery (X 5–6.5, 1.5 × 2.4 m) and south side at the cellar; barred | open only when the counterweight is flush (±0.05 m); close 1 s before it moves |
| Cistern cellar | X 4.5–10.5, Z −6–1 (6 × 7 m); floor Y −10; vault to Y −1; shallow water | reward under the grate at about (7, −2.5) |
| Floor grate | lower landing, X 6–8, Z −3.5 to −1.5; lift call lever on its west edge | a ground-level cue where players already stand and wait |
| Stair + trapdoor | 2 m spiral in the cellar's south-east corner rising 10 m; 1 × 1 m trapdoor at (9.5, −5), bolted from below; grace at (7.5, −5) | loop back to the checkpoint |

### Section (looking west through the counterweight well at X 5.75; 1 column = 0.5 m of Z, 1 row = 1 m of Y)

```
  30                         =============      <- top landing (keep), Y 30
                             |
  24                    ^^^^^--------|          <- pulley housing / gallery ceiling
                        |    |       |
  22                    |            |          <- interlock gate (Y 20-22.4) into the well
                        |            |
  20                    |#W##========|          <- weight flush with gallery (car at bottom)
                        |####|
  ..                    |    |                  well: 2.5 m wide, 33 m of travel space
  10                    |    |                  <- car and weight cross here on every ride
  ..                    |    |
   0   =T=====:::::===  |    |                  <- lower landing; T trapdoor, ::: grate
       ------------------    |                  <- cistern vault
  -2   |S               |    |
       |S               |    |                  S = spiral stair (projected)
  -8   |S                    |                  <- cellar gate (Y -10 to -7.6)
       |S                    |
 -10   |S================#W##|                  <- weight flush with cellar (car at top)
                        |####|
 -12                    |    |
                        ______                  <- well pit Y -13
  Z: -8  -6  -4  -2  0   2   4   6   8   10
```

The car shaft is behind this cut (X 0–4). The car's gallery opening is shown in plan A.

### Plans (north up, 1 character = 0.5 m; the counterweight is approximate at this scale)

Plan A shows the car at the step-off moment and the counterweight where it waits after you send the car down. They are never both at Y 20 at the same time.

```
Plan A, gallery level Y = 20               Plan B, lower landing Y = 0
   9 -###################                     4 -###        H     #########
      ###################                        ### cccccc H     #########
   8 -###              ##                     3 -### cccccc H     #########
      ###              ##                        ### ccCARc H     #########
   7 -###  L        B  ##                     2 -### cccccc H     #########
      ###              ##                        ### cccccc H##############
   6 -###              ##                     1 -### cccccc H##############
      ###              ##                        ###        H##############
   5 -###              ##                     0 -#   ______               #
      ####______###GGG###                        #                        #
   4 -###        H     ##                    -1 -#                        #
      ### cccccc H www ##                        #              ::::      #
   3 -### cccccc H wCW ##                    -2 -#              ::::      #
      ### ccCARc H www ##                        #              ::::      #
   2 -### cccccc H     ##                    -3 -#              ::::      #
      ### cccccc H#######                        #                        #
   1 -### cccccc H#######                    -4 -#                        #
      ###        H#######                        #                    TT  #
   0 -###################                    -5 -#                 g  TT  #
  X:   -1  1   3   5   7                         #     E                  #
                                             -6 -#####    #################
                                             X:   -1  1   3   5   7   9   11
c car   H grille   w counterweight   ___ opening / landing gate   GGG interlock gate
L lantern   B send-lever   ::: floor grate   T trapdoor   g grace   E entrance from the courtyard
```

### Timing (no script models movers; these are the numbers to tune)

| Event | Value |
|---|---|
| Car travel | Y 0 ↔ 30 at 2.0 m/s: 15 s, plus a 1 s start delay |
| Counterweight | mirrors the car (top = 20 − car Y), same speed |
| Car and counterweight cross | Y 10, 5 s into any full ride (+1 s delay) |
| Step-off window, going up | car floor from Y 19.3 to 21.8: 10.65–11.9 s after leaving the bottom (1.25 s) |
| Step-off window, going down | 5.1–6.35 s after leaving the top (1.25 s) |
| Send-lever → counterweight flush at the gallery | 16 s if the car is parked at the top; the lever is ignored while the car moves |
| Counterweight ride down | gate shuts 1 s, then 15 s of travel |
| Cellar chain | sends the counterweight back up to the gallery (the car goes down to the bottom) |

## Checks

- **Checked by script:** the route passes every check of the bundled 3D jump checker. Every node is reachable, nothing softlocks, all required falls are non-lethal, and the jump is landable from both ends of the window. The hardest link is the step-off at 50–70% of your jump height. The checker rates it tier 1 (very easy); I pitched it at tier 2 because of the moving take-off.
- **Skip scan:** found 8 unlisted pairs within jumping range (for example, top landing → car, lower landing → cellar). Each is closed by real geometry in this spec: the top landing's interlock gate, the floor grate, slabs, and the well walls.
- **Hand-checked, not machine-verified:** the lift timing, the window maths and the counterweight relation.

**Fixed during the play-through:**
- The explorer only sees the grate if they stand near it, so the call lever now sits on the grate's edge.
- A struggler who pulls the send-lever may think they're stranded. The car now passes the gallery again 5 s later, and the counterweight is visible through the gate bars the whole way up.
- The only lethal fall is walking into the empty shaft from the gallery (20 m). It's never required and reads as a deep shaft. Every other fall is free (1.8 m or less).
- On the counterweight, the camera would crush into a 2.5 m well. The grille now doesn't collide with the camera, so the camera can sit out in the car shaft (and frame the car passing).

## Reward

Players reach the reward by noticing things, not by hard execution, so it should be useful, not cosmetic: a unique weapon or talisman, or a rare top-tier upgrade material, plus a brakeman's note as lore. A fitting unique item would be a heavy chain weapon or a "counterweight" greathammer.

Don't make it a fall-damage ring. That changes the fall thresholds your whole castle is built around.

If you want a guard, put one dormant enemy in the cistern where it can be seen through the grate, so the risk is visible before you commit. Never put it at the cellar gate.

## Engine risks to test in your Unity build

- **Moving take-off:** does a jump inherit the car's +2 m/s going up? That raises the apex by about 0.2 m and helps. Going down, it hurts. Check that the mantle works from a moving platform. If it does, the window grows to about 1.65 s.
- **Platform riding:** the counterweight and car should be kinematic, moved in FixedUpdate, and both driven by one script so they can't drift apart. Apply the platform delta to the CharacterController.
- **Lintel and gates:** test the lintel push-out with someone straddling the sill. Test the interlock with the player standing in the gateway (it must refuse to close).
- **Online play:** a co-op partner or invader could move the lift while you're on the gallery. Every state still has a way out, but test it.

## Playtest questions (most-loved beat first)

1. **Signature:** at least half the players who ride the counterweight mention the passing car when asked "what do you remember?"
2. **Discovery:** at least 5 of 8 first-time players notice the gallery by their 3rd ride, and at least 3 try the step-off without being prompted.
3. **The reversal:** at least 80% of those who reach the gallery pull the lever and board the counterweight within 30 s, unaided. Watch for players backing away from the empty shaft thinking they're stuck.
4. **Execution:** at least 80% land the step-off within 3 tries. Log the attempts.
5. **Safety:** no unintended deaths in the shaft. Log fall deaths with their position.

<details><summary>Appendix: checker input and result</summary>

Spec tables (kit, moves, nodes, links) as checked, Unity Y-up:

| Node | Role | Landing | X | Y | Z |
|---|---|---|---|---|---|
| LB | start, checkpoint | 12x6 | 5 | 0 | -3 |
| CARG | car at step-off (floor 0.5 m below gallery) | 3.4x3.4 | 2 | 19.5 | 2 |
| GAL | gallery | 7x4 | 3.5 | 20 | 6 |
| CWG | counterweight at gallery | 2x2 | 5.75 | 20 | 2.75 |
| CWC | counterweight at cellar | 2x2 | 5.75 | -10 | 2.75 |
| CEL | goal, reward, secret | 6x7.5 | 7.5 | -10 | -2.25 |
| TOP | rest | 6x6 | 2 | 30 | 7 |

Kit: width 0.8, height 1.8, damage 5 m, lethal 14 m. Moves: jump 3.5 m / 1.0 m; mantle 1.6 m.

```
CARG->GAL  jump  0.3  0.5  50%  routine  critical, along, window 1.25s
PASS consistency, reachability, critical-max, softlock, respawn, fail-stated,
     falls, depth-axis, skip-scan (after listing 13 blocked pairs), visibility
Window edges: rise 0.7 = 70% routine; drop 1.8 m = free/committed; mantle at rise 1.5 = 94% (not relied on)
Tier estimate: 1 Very easy (hardest link 50%)
RESULT: PASS
```

To re-run it, use the level-design skill's `scripts/jump_links.py` with `--up y` on these tables.
</details>
