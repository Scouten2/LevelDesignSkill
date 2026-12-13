# Mission: "Low Water" (rescue 2 hostages from a half-flooded subway station, 8 turns)

**The idea:** the station is tilted. The west end (ticket hall) is dry and the east end (tunnel mouth) is underwater, and **the water is the timer**. The east track beds flood at turn 4, the middle ones at turn 6, and at the end of turn 8 the platform goes under. The dry island platform is the fast, exposed route. The flooded track beds on either side are slow, covered flanking trenches, and the rising water closes them from east to west. So the longer you wait, the fewer routes you have.

The squad has to move because the water is visibly rising. It has to choose between staying together and splitting up, because the two hostages sit on different lines (a booth in the middle of the platform, and a train car stranded on the south track). It also has to choose between the two evac zones: the safe one is far away, and the near one is where the enemy reinforcements land.

## Assumed numbers (change them to match your game)

| Rule | Value used to lay out this map |
|---|---|
| Scale | 1 tile ≈ 1.5 m; grid 40×20 (cols×rows), coordinates `(col,row)`, origin top-left |
| Move | 7 tiles per move action; dash (2 actions) = 14 tiles |
| Sight | 12 tiles; full cover, walls and the train block line of sight, half cover doesn't |
| Shallow water (`~ : ;`) | 2 move per tile |
| Deep water (after a flood) | swim at 3 move per tile, can't shoot or overwatch; hostages and carried units can't enter |

If your move or sight range is different, scale the map horizontally by the same ratio so the turn counts below stay true.

## The map

```
   0         1         2         3
   0123456789012345678901234567890123456789
00|########################################
01|###############~~~~~~~~::::::::;;;;;;;;#
02|###############~~~~OO~~::::::::;o;;;;;;#
03|###############~~~~~~~~:::o::::;;;;;;;;#
04|####-------o--H~~~~~~~~::::::::;;;;;;;;#
05|####-OO--o-o------------H---------H--^-#
06|####-OO-------------O--o----O---O----gg#
07|#----------------oe------oe----------ge#
08|#Ess-------o-----o----#####--OO---oo-gg#
09|#E@--o--O--o---O------#-h-#e-OOe-----EE#
10|#E------O--o---O------#---#--OO------EE#
11|#Ess-------o-----o----##/##--OO-o----gg#
12|#----oo----------oe------oe----O-----gg#
13|####----------------O--oo---O-----e--gg#
14|####-----o-o---------H---------------^-#
15|####-------o--H~~~~~~~~:::::TTdTTTdTT;;#
16|###############~~~~~~~~o::::d----h--T;;#
17|###############~~~o~~~~:::::TTTTTTTTT;;#
18|###############~~~~~~~~::x:::::;;;;;;;;#
19|########################################
```

**Legend**

| Glyph | Meaning |
|---|---|
| `#` | wall |
| `-` | dry floor (platform level, tier 0) |
| `~` | track bed, shallow water for the whole mission (tier −1) |
| `:` | track bed, shallow; **turns deep at the start of turn 6** |
| `;` | track bed, shallow; **turns deep at the start of turn 4** |
| `O` / `o` | full cover / half cover (half cover can be vaulted if your rules allow it) |
| `H` | maintenance ladder: the only places to climb out of the track bed |
| `g` / `^` | maintenance gantry (tier +1, high ground) / stairs up to it |
| `T` / `d` | train car hull (full cover, blocks LOS) / train door |
| `/` | booth door |
| `x` | breaker box (shootable hazard) |
| `@` `s` | squad deployment |
| `E` | evac zones (A west, B east) |
| `h` | hostages |
| `e` | enemies |

**Key objects**

- **Deployment:** (2,9) (3,8) (2,8) (2,11) (3,11). This is the street stairwell.
- **EVAC A (street stairs):** (1,8)–(1,11). It's safe and far away.
- **EVAC B (emergency shaft on the gantry):** (37,9) (37,10) (38,9) (38,10). It's close to H2, and it's where the reinforcements drop.
- **H1, the station agent:** (24,9), inside the booth. The booth door is at (24,11). H1 can walk once freed (unarmed, follows orders).
- **H2, the wounded engineer:** (33,16), inside the train car. The doors are at (30,15) and (34,15) on the platform side, plus a rear door at (28,16) that opens from the south track bed. H2 has to be carried; the carrier can move but can't shoot or overwatch.
- **Pod 1 (2 troopers):** (18,7) (18,12), behind sandbags facing west.
- **Pod 2 (2 troopers + officer):** (26,7) (26,12), plus the officer at (27,9) behind the booth.
- **Pod 3 (2 troopers + heavy):** (31,9) behind the collapsed slab, (34,13) at the train doors, and the heavy on the gantry at (38,7).
- **Breaker box:** (25,18). Shooting it (1 action) electrifies all the south track-bed water that connects to it until the next turn.
- **Collapsed ceiling slab:** (29–30, 8–11). It's full cover and splits the platform into a north lane and a south lane, each 3 tiles wide.

### Section (north–south cut through col 33)

```
         row: 0   1 2 3 4   5 . . . . . . . . 14  15 16 17  18   0=wall
                          |                    |  [ TRAIN  ]
   tier  0                |____ platform ______|  [ car    ]
   tier -1   ~~~~~~~~~~~~~|  lip 1.2 m        |~~[________]~~~~
             north track bed                     south track bed
```

The gantry (tier +1, about 3 m up) runs along the east wall over the end of the platform (cols 37–38, rows 6–13), with stairs at (37,5) and (37,14).

## Map rules

- **Track beds are trenches.** You can drop in anywhere at no extra cost, but you can only climb out at the `H` ladders (14,4) (14,15) (24,5) (21,14) (34,5), or through the train's rear door. A unit in a track-bed tile next to the platform edge has **full cover against anyone on the platform**, and platform-level enemies only spot it within 4 tiles. **The gantry sees into the trenches normally**, so the trench flank has a counter: the heavy at (38,7) watches the east half of the north trench.
- **The flood is telegraphed.** A water gauge on the HUD shows the next flood turn, and tiles that will flood next turn are tinted a darker blue one turn ahead. Units standing in a tile when it floods aren't killed; they're just swimming.
- **Reinforcements are telegraphed and late.** At the end of the enemy phase on turn 4, a red strobe and hatch noise mark the shaft. At the end of the enemy phase on turn 5, 2 troopers drop onto the gantry next to EVAC B. They don't act until the enemy phase of turn 6.
- **Win condition:** both hostages are inside an evac zone and extracted (1 action) before the end of turn 8. Soldiers can extract at either zone.
- **Freeing H2 makes noise.** The train door is jammed, so Pod 3 activates when H2 is freed, even if nobody in it has seen you.

## How the mission should play out

### Activation lines

These come from a line-of-sight check from every pod member at 12-tile sight:

- **Pod 1** first sees you at **col 6**, in the middle of the ticket hall. Deployment isn't visible to any pod.
- **Pod 2** first sees you at **col 14**, the landing just past the turnstiles. Fight Pod 1 from the hall (col ≤ 13) and you won't pull Pod 2.
- **Pod 3** first sees you at **col 23**, level with the booth. Fight Pod 2 from cols 14–22 and Pod 3 stays asleep, because the slab and the train block its view.

So the map naturally produces **one pod at a time**, as long as you respect the lines. Overrunning a line is a double pull, and that's a readable mistake.

### Turn by turn (intended pace for a careful player)

| Turn | Beat | Intensity (1–5) | What the map asks |
|---|---|---|---|
| 1 | Deploy, read the station | 2 | Move into the ticket hall (booth (5–6,5–6) and ticket machines (8,9–10) are full cover). Pod 1 is spotted from col 6. Decide who goes forward. The HUD gauge shows "east floods T4". |
| 2 | Pod 1 at the landing | 3 | A small fight against west-facing sandbags. **Teaches the trench:** a soldier who takes the ladder (14,4) into the north track bed gets onto Pod 1's flank, (18,4) to (18,7), in full cover. |
| 3 | Push to the west platform, scout Pod 2 | 2 | Pillars at (20,6)/(20,13) are the line to stop on. **The big decision:** stay together, or send 2 soldiers down the south trench toward the train's rear door before it floods at turn 6. |
| 4 | Pod 2 at the booth, free H1; **east track floods** | 4 | Officer behind the booth, troopers behind sandbags. The north trench (ladder at (24,5)) flanks the north trooper. Free H1 from inside the booth. Water roars in from the east; the reinforcement strobe starts. |
| 5 | Regroup behind the slab | 2 | The breather. Pod 2 is dead and the slab blocks Pod 3's line of sight. Heal, set an overwatch line on col 22, send H1 west (29 tiles to EVAC A, about 2 dash turns) or keep it with the squad. Reinforcements land at the end of the turn. |
| 6 | Pod 3 + gantry heavy, free H2; **mid track floods** | 5 | The climax. North lane or south lane around the slab. The heavy holds high ground; take it from the stairs (37,5)/(37,14). If Pod 3 troopers stand in the south track water, shooting the breaker box hits them. Freeing H2 activates anything left in Pod 3. Reinforcements act this turn. |
| 7 | Extraction run | 4 | Carry H2 to EVAC B (10 tiles, through the reinforcements) or to EVAC A (37 tiles, about 3 dash turns, which is too late from here). |
| 8 | Final extraction | 1 | Extract whatever is in an evac zone. Water reaches the platform lip. |

### Three plans the map supports

1. **Stay together, extract east (the default).** Clear the pods in order, bring H1 along, and take EVAC B by force on turn 7 or 8. This plan is safest in fights and riskiest on time: it has about one turn of slack. The reinforcements are the final exam.
2. **Split at turn 3.** Two soldiers fight Pod 2 and walk H1 out through EVAC A. The other two wade the south trench under the platform lip to the train's rear door at (28,16) and must get there before turn 6, when cols 23–30 flood. They free H2 (which wakes Pod 3) and then have two choices: run H2 straight up to EVAC B, or carry it back west through the trench to the ladder at (21,14) and then out to EVAC A. Going west only works if they leave on turn 5, because a carried hostage can't swim. Fast, clever and fragile: two soldiers against an awake Pod 3 is a coin flip.
3. **Lure and leave.** Pull Pod 3 west into the mid platform with overwatch, then send a fast soldier around the other lane to free H2. This plan uses the slab's two lanes as a loop.

None of these is forced. The map is built so that the order of the hostages, the evac zone, and whether you split are all real choices.

## Route lengths (measured on the map)

| Route | Tiles | At 7 tiles per move |
|---|---|---|
| Deploy → H1 (dry platform) | 29 | 2.1 dash turns |
| Deploy → H2 (dry platform) | 37 | 2.6 dash turns |
| H1 → H2 | 19 | 1.4 dash turns |
| H2 → EVAC B | 10 | 0.7 dash turns |
| H2 → EVAC A (carrier) | 37 | 2.6 dash turns |
| H1 → EVAC A | 29 | 2.1 dash turns |
| Deploy → train rear door via south trench | 37 | 2.6 dash turns (same length as the platform, but in cover) |

The full "together" route (deploy → H1 → H2 → EVAC B) is 58 tiles. That's about 52% of the squad's maximum movement over 8 turns, which leaves roughly half the actions for shooting. If playtests show the timer is too harsh, move the floods one turn later or move H2's train 3–4 columns west; don't add turns.

## Topology

```mermaid
flowchart LR
  Deploy["Street stairs: deploy + EVAC A F0"] --> Hall["Ticket hall F0"]
  Hall --> Landing["Landing F0"]
  Landing --> West["West platform: Pod 1 F0"]
  West --> Mid["Mid platform: Pod 2 F0"]
  Mid --> Booth["Booth: H1 F0"]
  Mid --> NLane["North lane F0"]
  Mid --> SLane["South lane F0"]
  NLane --> East["East platform: Pod 3 F0"]
  SLane --> East
  East --> Train["Train car: H2 F0"]
  East -->|"↑stairs"| Gantry["Gantry + EVAC B F1"]
  Landing -.->|"↓drop"| NTrench["North trench F-1 (east half floods T4)"]
  NTrench -->|"↑ladder"| Landing
  NTrench -->|"↑ladder"| Mid
  NTrench -->|"↑ladder"| East
  Landing -.->|"↓drop"| STrench["South trench F-1 (floods T6 at cols 23-30)"]
  STrench -->|"↑ladder"| Landing
  STrench -->|"↑ladder"| Mid
  STrench -->|"rear door"| Train
```

## Watch for in playtests

- **Timer feel.** Prediction: careful players reach H2 on turn 6. If most players are still fighting Pod 2 on turn 5, push the floods back one turn.
- **The trench lesson.** Prediction: at least half of players use a ladder by turn 4. If nobody does, make the ladder at (14,4) more visible (light it, and put a dead trooper in the water).
- **Double pulls.** Log the turn each pod activates. A double pull on turns 1–3 means the activation lines aren't readable; mark them with lighting changes (the turnstiles, then the pillars at col 20).
- **Breaker box.** Count how often players use it, and how often the AI uses it against them. If the AI kills a soldier with it unexpectedly, add a 1-turn sparking telegraph.
- **Unmodelled risks:** hit chances, enemy AI movement, and whether the reinforcements make EVAC B too punishing. Test those with paper tokens for 3 turns before you build it in 3D.

---
**What I checked:**
- **Map format and contents** (script check): the grid is 40×20 and rectangular, uses only the legend's glyphs, is sealed by walls, and has 2 hostages and 8 enemies.
- **Reachability and route lengths** (my own pathfinding script using the rules above: water costs, ladder-only climbs, gantry stairs, deep water after each flood): every walkable tile is reachable from deployment, and both hostages can reach both evac zones in every water state without swimming.
- **Lines of sight** (my own script, 12-tile sight, trench rule included): no pod sees deployment, and the activation lines are at cols 6, 14 and 23.
- **Mission structure** (script check): the start-to-extraction graph is reachable with no softlocks. It has 6 loops; the flank routes show up as those loops.
- **Turn-by-turn pacing** (script check): it has a rest before and after each peak, at most one new idea per turn and no flat stretches. The respawn-cost check doesn't apply, because soldiers don't respawn.
- **Not checked:** combat difficulty, hit odds and AI behaviour.
