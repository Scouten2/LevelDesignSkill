# The Bell Loft: a lift step-off detour for your 30 m shaft

**The idea in one line:** riding the lift, players catch a lit loft with a glinting item in a ruined bell tower outside, through the shaft's barred windows. One window halfway up has its bars bent out. Step off the moving car onto its broken balcony, jump two stumps of a collapsed bridge, mantle into the loft, take the item and drop down through the tower to a barred door that opens beside the lift's bottom landing.

It's built like the Elden Ring ones: small, cued by one oddity in the architecture, cheap to fail, and it loops back so nobody has to walk the hard part twice.

| | |
|---|---|
| Type | hidden detour off the critical path (the lift is the main path; the detour never blocks it) |
| Think / Do | mostly Think (noticing it and timing the step-off); the jumps themselves are routine |
| Reward | something worth a detour: a unique weapon or talisman, or a rare upgrade material. Observation-type secrets earn real items; pure-skill ones would get cosmetics. |
| Discovery | the loft is visible from the car on every ride, up and down; the take-off cue is the one window with its bars bent out |
| Camera | your normal free third-person camera. Every jump faces east, away from the shaft, so the gaps run along the view (into the screen) and are kept short and wide for that. |
| Failure model | a miss falls about 10 m onto a chapel roof: it hurts, doesn't kill, and a ladder takes you back to the lift |
| Difficulty | about tier 3 of 8 (Medium). Hardest link is 75% of its move, and the only timed part is a 1.6 s step-off window. |

## How it plays

1. **Seen first.** The east wall of the shaft has barred windows at about 11 m, 17 m and 23 m. Through them, about 15 m away, you can see the top of a ruined bell tower with warm light inside and an item glinting on the floor. You see it every time you ride, with no prompt.
2. **The cue.** The window at 17 m is the only one with its bars bent out and a stub of broken balcony behind it. Give it daylight and a torn banner flapping in the wind. The bars on the other windows sit 0.3 m apart (narrower than the 0.8 m player), so they read as closed.
3. **The step-off.** As the car passes the broken window, walk or jump onto the balcony (SL). The gap between the car and the wall is 0.3 m, so a badly timed try just carries on riding, and you try again on the way back.
4. **Safe vantage.** The balcony is safe to stand on, and from it you can see the whole route: two bridge piers (P1, P2) and the loft. Nothing is committed yet.
5. **Two jumps and a mantle.** A short jump onto pier 1, a sprint jump to pier 2, then a mantle up into the loft (LF). The piers are 4 m long, so there's room to sprint.
6. **Payoff.** The item lies in the loft, lit and with nothing to fight. Put any enemy somewhere other than the jumps. A sleeping one on the inner floor below is fine.
7. **Loop back.** Part of the loft floor has collapsed. Drop 4 m to the inner floor (TF), take the spiral stair down, and unbar a door (D) that opens into the courtyard next to the lift's bottom landing. From then on it's a permanent shortcut into the tower, though the loft stays out of reach from below because the 4 m drop can't be climbed back up.

```mermaid
flowchart LR
  LB["LB lift bottom + bonfire (F0)"] ---|"⇅lift (critical path)"| LT["LT lift top: main path (F3)"]
  LB -. ⇅lift, step off at 17 m .-> SL["SL broken balcony (17 m)"]
  SL -.->|jump 72%| P1["P1 pier (16.4 m)"]
  P1 -.->|jump 69%| P2["P2 pier (16.4 m)"]
  P2 -.->|mantle 1.2 m| LF["LF loft: REWARD (17.6 m)"]
  LF -.->|↓drop 4 m one-way| TF["TF inner floor (13.6 m)"]
  TF --> TB["TB tower base"]
  TB -.->|barred door, shortcut| LB
  P1 -. miss .-> RF["RF chapel roof (7 m)"]
  P2 -. miss .-> RF
  RF -.->|kick-down ladder| LB
  LT -. vista through bars .- LF
```

## Blockout numbers (Unity, metres, Y up)

Positions are the centre of each standing surface. Size is X × Z. The shaft is centred on (0, 0), and the route runs along +X (east).

**Kit.** Your numbers, plus three I had to assume. Please measure those in a test gym.

| Kit | Value |
|---|---|
| player width | 0.8 |
| fall damage from | 5 m (measured from the jump's apex, assumed) |
| lethal from | 14 m |
| sprint jump | 3.5 m flat, 1.0 m rise |
| short jump (under about 2 m run-up) | **assumed** 2.4 m flat, 0.8 m rise |
| mantle | 1.6 m rise, **assumed** 0.4 m reach |
| jump into a mantle | **assumed** reaches a ledge 2.6 m up at up to 1.75 m out |
| player height | **assumed** 1.8 m |

**Standing surfaces**

| Node | What it is | Size (m) | X | Y | Z | Seen from |
|---|---|---|---|---|---|---|
| LB | lift bottom landing + bonfire | 3 × 3 | 0 | 0 | 0 | |
| LT | lift top landing (main path) | 3 × 3 | 0 | 30 | 0 | |
| LC | lift car at the step-off moment | 3 × 3 | 0 | 17.4 | 0 | |
| SL | broken balcony in the bent-bar window (x 1.8 to 5.0) | 3.2 × 2 | 3.4 | 17.0 | 0 | car |
| P1 | bridge pier top (x 7 to 11) | 4 × 2.4 | 9.0 | 16.4 | 0 | balcony, car |
| P2 | bridge pier top (x 13.4 to 17.4) | 4 × 2.4 | 15.4 | 16.4 | 0 | balcony, P1 |
| LF | bell loft, reward (x 17.4 to 21.4) | 4 × 4 | 19.4 | 17.6 | 0 | car (every ride), balcony, piers |
| TF | tower inner floor | 4 × 4 | 19.4 | 13.6 | 0 | loft |
| TB | tower base, barred door to the courtyard | 4 × 4 | 19.4 | 0 | 0 | |
| RF | chapel roof under the piers (x 4 to 17) | 13 × 12 | 10.5 | 7.0 | 0 | |

**Links**

| From → To | Move | Gap | Rise | % of move | A miss means |
|---|---|---|---|---|---|
| car → balcony | step/jump | 0.3 m | −0.4 m at the chosen moment | 8% | nothing: you keep riding (timed, 1.6 s window) |
| balcony → P1 | short jump | 2.0 m | −0.6 m | 72% | fall to the chapel roof (about 10.8 m, hurts) |
| P1 → P2 | sprint jump | 2.4 m | 0 | 69% | fall to the chapel roof (about 10.4 m, hurts) |
| P2 → loft | mantle | 0 | +1.2 m | 75% | fall to the chapel roof (9.4 m, hurts) |
| loft → inner floor | drop | | −4.0 m | | committed, no damage, one-way |
| inner floor → tower base → courtyard | stairs, door | | | | shortcut door opens from the tower side only |
| chapel roof → courtyard | kick-down ladder | | −7 m | | one-way until kicked down |

**Section (looking north, 1 character = 1 m across; rows are the key heights, not to vertical scale)**

```
  y m   -2  2   6   10  14  18  22  x m
+30.0   |LT|#  (top landing: main path continues)
+21.6   |  |#              /^^^^\
+17.6   |  |               |_**_|  LF loft floor, ** = reward
+17.4   |LC|
+17.0   |  |---            |    |  SL broken balcony (window opening 17-21 m)
+16.4   |  |#    ----  ----|    |  P1, P2 pier tops
+13.6   |  |#     II    II |____|  TF inner floor (4 m drop from LF)
+7.0    |  |# /////////////| S  |  RF chapel roof; S spiral stair; H ladder; D door
+0.0   _|LB|_____H_________|_D__|____
```

**Plan (top view, 1 character = 1 m; LC = shaft, SSS = balcony, P = piers, / = chapel roof at 7 m, 9.4 m below the piers, > = jump and camera direction)**

```
      -2  2   6   10  14  18  22  x m (east)
z+6         ///////////// (chapel roof RF, y 7)
z+2   ##### /////////////######
z+1   #  ## ///PPPP//PPPP#    #
z 0   #LC SSS>>P1PP>>P2PP> LF # > = camera / jump direction
z-1   #  #SSS//PPPP//PPPP#    #
z-2   ##### /////////////###D##
z-6         /////////////
```

## The lift

- **Speed 2 m/s** (a 15 s full ride, which suits a Souls lift). The car is level with the balcony at 8.7 s on the way up.
- **Step-off window = (highest step-up + deepest drop the opening allows) ÷ lift speed = (1.0 + 2.2) ÷ 2 = 1.6 s.** The 2.2 m comes from making the broken window 4.0 m tall (17–21 m) minus a 1.8 m player. If you want a faster lift, make the window taller to keep the window at 1.2 s or more. At 3 m/s it needs to be about 5 m tall.
- **Car-to-wall gap 0.3 m** on every side. Nobody falls down the shaft from the car, and a mistimed try costs one more ride.
- **Call levers at top and bottom.** After a step-off the empty car carries on. Without levers, waiting for it becomes most of what a miss costs.
- **The empty shaft.** When the car is at the bottom, the top landing opens onto a 30 m drop. That's classic Souls, but do it on purpose: a lip or gate at the top edge, or accept it as a lethal fall.

## Heights to keep clear while blocking out

- **Fall bands from your metrics:** free up to 2.6 m (jump plus mantle), committed 2.6–4.5 m, costly 5.5–12.6 m, lethal over 15.4 m. Leave **4.5–5.5 m and 12.6–15.4 m empty**: no drop on or near the route should land in "maybe it hurts, maybe it kills". The design's drops are 4.0 m (loft → inner floor) and about 9.4–10.8 m (any miss onto the chapel roof).
- **Mantle dead zone:** no ledge that looks climbable between 1.49 m and 1.84 m anywhere near the route. The loft sill is 1.2 m above P2, deliberately comfortable.
- **"Looks makeable" gaps:** nothing between about 3.5 m and 4.6 m flat that looks like a jump. Anything meant to look impossible should be well beyond that.
- **Walls that matter:** the tower's walls must stop anyone jumping or mantling from the inner floor (TF) straight back out to P2. Mantle range would allow it otherwise. The shaft walls stop anyone reaching the balcony or the piers from the top landing.

## Unity-specific things to test (none of this is modelled by the check)

- **Leaving a moving platform.** Depending on how your CharacterController handles platforms (parenting, or adding the platform's velocity), jumping off the rising car can add 2 m/s upward and change the arc. Test both directions of travel.
- **Getting caught on the lintel or lip.** A player standing half on the car and half on the balcony as the car rises must not get crushed. Chamfer the balcony edge and the window lintel, or push the player off cleanly.
- **Mantling from a moving car.** Decide whether it's allowed. The window maths only counts the 1.0 m jump for stepping up.
- **Camera in the shaft.** Make sure camera collision against the shaft walls and window frames doesn't pull the camera into the player's back at the moment they need to see the balcony. The bars must not trigger camera collision.
- **Run-up.** Sprint jumps need a run-up. The balcony is only 3.2 m deep, so that jump is sized for the assumed short jump. Check your sprint reaches full speed within the 4 m pier tops.

## Playtest plan

- **Is it seen?** Target: most first-time players notice the loft during their first two rides. If not, brighten its light or add an item glint before adding anything louder.
- **Is the cue read?** Target: players who try it try it from the right window. If they try the barred ones, make the bent bars and the daylight stronger.
- **Is the timing fair?** Target: most of those who try step off within three rides. Log missed step-off attempts and falls onto the chapel roof.
- **Does the loop land?** Watch for the moment players open the door and realise they're beside the lift: you want that small "oh".
- **Art pass check:** the bent bars, the balcony stub, the loft light and the clear sightline from the car are the parts to protect. Window ornament and banners are free to change.

## Things I assumed (tell me if they're wrong and I'll re-check)

Lift speed 2 m/s; player height 1.8 m; mantle reach 0.4 m; a short jump of 2.4 m with under 2 m of run-up; a jump-into-mantle reaching 2.6 m; fall damage measured from the jump's apex. The reward, the bell tower and the chapel roof are suggestions. Any building of roughly those sizes in those positions works.

---
*Verification:* the jump table above passes the bundled jump-link check: the loft is reachable, every link is at or below 75% of its move, every miss is survivable and leads back to the lift, there are no softlocks, and there are no unintended skips once the shaft and tower walls are counted. The tier estimate is 3 of 8. Not checked: the lift timing (worked out by hand above), camera, physics on the moving car, and whether the loft is visible from the car. Those are on the playtest list.
