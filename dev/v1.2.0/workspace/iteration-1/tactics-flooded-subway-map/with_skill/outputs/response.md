# "Live Wire": hostage rescue in a half-flooded subway station

**The idea:** the flooded track bed between the two platforms is the whole map's hinge, and a single breaker decides what it is. With the power **off** it is a slow wading shortcut straight to the first hostage. With the power **on** it is an electrified moat that hurts anyone standing in it, on either side. Both sides can flip the breaker, so control of it is what the mission is about.

**Signature moment** (what players should tell their friends): *"I cut the power and waded into the stalled train to grab the first hostage. Their whole squad jumped down into the tracks to flank me, and the guy I'd left on the breaker switched it back on and lit them all up."*

It's an XCOM-style map: hidden information, pods that activate when spotted, 4 soldiers with 2 actions each, and an 8-turn limit.

---

## 1. Mission rules this map adds

| Rule | Detail |
|---|---|
| **Live water** | Power starts **ON**. A unit takes **3 damage** if it is in water when the power comes on, when it enters a live water tile (once per move), and when it starts its turn in live water. This applies to everyone, hostages included. Sparks, a blue glow and a hum show which tiles are live, and the move preview shows "-3" on any path through them. |
| **Dark water** | Power **OFF**: water tiles cost 2 movement (wading) and give no cover. |
| **Always dry** | The train car interior, the footbridge, both platforms and the office are never electrified. This never changes. |
| **Breaker** `B` | Any unit standing on it can flip it for 1 action. It stays where it was left. |
| **Engineer** | Pod 1 has one, marked with an icon. If he's alive, any of your units is in dark water, and he can reach the breaker this turn, he goes and switches it on. The UI warns you: "Engineer can reach breaker." |
| **Office shutter** `S` | Opens for 1 action while the power is on, or can be pried open by one soldier for 2 actions with the power off. |
| **Hostages** | To free one, a soldier stands next to it and spends 1 action. From the next turn the hostage is a controllable unit: same move as a soldier, no weapon, uses cover. |
| **Win** | Both hostages are in the evac zone `x` by the end of turn 8. Soldiers left behind are lost (your usual rule). |
| **Reinforcements** | The service door `R` flashes amber at the end of turn 4. Two troopers come through at the end of turn 5, and they **don't act until turn 6**. |

**Assumed metrics** (swap in your own): 1 tile ≈ 1.5 m, so the map is about 51 × 30 m. A move action is **7 tiles** and a dash is 14. Water costs 2 per tile and vaulting half cover costs 2. Every timing below comes from these numbers; the command to re-run them is at the end.

---

## 2. The map

Grid 34×20 (cols×rows), `(col,row)`, origin top-left. North is up.

```
   0         1         2         3
   0123456789012345678901234567890123
00|##################################
01|#--------------------#-h--H-#xxxx#
02|#---hh----hh---hh----#------#xxXx#
03|#--------------------###S####xxxx#
04|#-------F----F----F------E-----###
05|#---------------E---FFhh--h--^^###
06|#--------------------------F-^^###
07|###~~~~~~~TTTdTTTTTdTTTT~~~~~==###
08|###~~~~~~~TcccccHccccccT~~~~~==###
09|###~~~~~~~TchccchcccchcT~~~~~==###
10|###~~~~~~~TTTdTTTTTdTTTT~~~~~==###
11|###~~~~~~~~~~~~~~~~~~~~~~~~~~==###
12|###~~~~~~~~~~~~~~~~~~~~~~~~~~==###
13|###~~~~~~~~~~~~~~~~~~~~~~~~~~==###
14|#----------------------------^^-R#
15|#-----h---hh-----hh----h-----^^###
16|#-@D----F-----F-----F-----F----###
17|#-DD------------FF-------------###
18|#----------#B#----E------------###
19|##################################
```

**Legend**

| Glyph | Meaning |
|---|---|
| `#` | wall / collapsed tunnel (blocks movement and sight) |
| `-` | platform floor |
| `~` | flooded track bed, 0.8 m deep (live or dark, depending on the breaker) |
| `F` | full cover: platform columns, kiosk, locker bank, ticket machine (blocks sight) |
| `h` | half cover: benches, sandbags, car seat banks (vaultable, doesn't block sight) |
| `T` / `c` / `d` | train car shell (full cover, blocks sight) / car interior (dry) / car doors |
| `=` / `^` | footbridge, 4 m up / stairs to it |
| `@` `D` | deployment zone (4 soldiers) |
| `H` | hostage |
| `E` | pod (marks the leader's tile; the rest of the pod is placed around it) |
| `B` | breaker panel |
| `S` | office shutter |
| `R` | reinforcement service door |
| `X` `x` | evac zone (street stairs) |

**Key objects:** deploy (2,16) (3,16) (2,17) (3,17); breaker (12,18); hostage A in the car (16,8); hostage B in the office (26,1); shutter (24,3); pod 1 + engineer (18,18); pod 2 (16,5); pod 3 (25,4); reinforcement door (32,14); evac zone (29–32, 1–3); car doors (13,7) (19,7) (13,10) (19,10); footbridge (29–30, 7–13).

**Section through the car (north–south, col 16):**

```
         N platform | north track: stalled car  | south track      | S platform
 +3.2 m             |  ┌──── car roof ────┐      |                  |
  0.0 m  ═══════════|  │ car floor (dry)  │      |                  |═══════════
 -0.6 m             |~~└──────────────────┘~~~~~~~~~ water ~~~~~~~~~|
 -1.4 m             |____________ track bed ________________________|
 Footbridge (cols 29–30): deck at +4.0 m with railings (half cover); stairs at rows 5–6 and 14–15.
```

Dropping into the trench is free. Units climb out onto a platform anywhere at the normal tile cost. The footbridge is the only high ground: it sees about 230 floor tiles, the most of any position on the map, so it's a scouting perch as well as a crossing.

**Topology**

```mermaid
flowchart LR
  DEP["Deploy SW · F0"] --> SP["South platform · pod 1 + engineer"]
  SP --> BRK["Breaker alcove"]
  SP -. "wade 3 tiles (dark only)" .-> CAR["Stalled car · hostage A · dry"]
  SP -. "long wade 7 tiles (dark only)" .-> NPW["North platform west"]
  CAR --> NP["North platform · pod 2"]
  NPW --> NP
  SP --> BR["Footbridge · F1 · always dry"]
  BR --> NPE["North platform east · pod 3"]
  NP --> NPE
  NPE -->|"req: power ON or pry 2 actions"| OFF["Office · hostage B"]
  NPE ==> EVAC["Evac stairs NE"]
  RD["Service door · reinforcements T5"] --> SP
```

---

## 3. How the mission plays out

### The three ways across

| Route | Cost from deploy to hostage A | Risk |
|---|---|---|
| **Through the car** (power off) | 25 tiles, **4 moves** | 3 tiles of open water to the car's south door. The engineer can switch the power back on while you're in it. Inside the car is a full-cover bunker. |
| **Footbridge** (always dry) | 57 tiles, **9 moves** | Takes about 2 turns longer, and you then meet pod 2 head-on along the north platform. Gains you height. |
| **Long wade west** (power off) | 7 tiles of water, so at least one move ends mid-trench | The fastest route onto the north platform's west end, but you end a move standing in water with no cover. |

Turning the power off saves about 5 moves (2½ turns) on the way to hostage A, and the 8-turn clock is built around that saving.

### Turn by turn (the intended best line)

**Turn 1. The descent.** The squad comes down the street stairs and the first thing they see is the trench sparking. A lit "750 V" sign marks the breaker 12 tiles east, and the hostage beacon pulses on the stalled car. Moving east toward the benches and columns spots **pod 1** (two troopers and the engineer) around the kiosk. Contact happens where there's plenty of cover: benches at (10–11,15), columns at (8,16) and (14,16).

**Turn 2. The fight for the switch.** The engineer is the priority target, because while he's alive the water isn't safe even when it's dark. Once pod 1 is down, one soldier (call them the Sparky) takes the breaker. The alcove covers them from the sides, and from it they can see the car's south door and the west half of the trench.

**Turn 3. Lights out.** The Sparky cuts the power: the water goes dark and quiet and the sparks stop. Two soldiers who ended turn 2 on the platform edge reach the car's south door in exactly **one move** (7 tiles; checked by script) and use their second action to get next to hostage A. The car's shell blocks pod 2's view, so you get inside without a fight. The fourth soldier holds overwatch on the platform edge.

**Turns 4–5. The car siege and the flip.** Free hostage A. Opening or looking through a north door spots **pod 2**, two tiles away on the north platform. With the water dark, pod 2's AI does what XCOM AI likes to do and flanks: it drops into the north track (cols 3–9 or 24–28) to come round to the car's south doors, or wades toward the breaker (3 moves away while it's dark, 7 while it's live). Then the Sparky switches the power back on, every enemy in the water takes 3 damage, and the flank collapses. **This is the signature moment.** At the end of turn 4 the service door starts flashing amber.

**Turn 5. Breathe.** Pod 2 is broken, hostage A is safe inside the car, and the squad regroups on the north platform. The locker bank at (20–21,5) is placed so pods 2 and 3 can't see each other (checked by script), so this fight doesn't pull pod 3 in early. The reinforcements come through the door at the end of the turn but can't act yet.

**Turn 6. The office.** **Pod 3** is dug in behind sandbags in front of the office. The power is on, so the shutter opens for 1 action. If you left it off, prying it open takes 2. A second soldier steps in and frees hostage B (3 tiles from the shutter). Meanwhile the Sparky has to leave the breaker this turn at the latest (38 tiles = 6 moves to evac), which gives them the mission's hardest choice:
- **Leave the power on and walk the south platform to the footbridge.** That takes them right past the service door the reinforcements just came through.
- **Switch it off and wade north.** It's the same distance (38 tiles), but now the reinforcements can wade too, so the moat is gone.

**Turns 6–7. Moat and bridge (crescendo).** With the power on, the reinforcements' only way to the evac stairs is the 2-tile-wide footbridge (18 tiles, 3 moves from their door), so overwatch on the bridge's north end holds them off. With the power off, they cross the trench in one turn and come at the escort from the water.

**Turn 8. Evac.** Hostage A needs 3 moves to reach the evac zone (21 tiles) and hostage B needs 2 (14 tiles). Decide who climbs out first and who stays back to cover.

### Deadlines (from the path checks)

| Unit | Path to evac | Latest safe turn |
|---|---|---|
| Hostage A | 21 tiles = 3 moves | **freed by end of turn 6** |
| Hostage B | 14 tiles = 2 moves | **freed by end of turn 7** |
| The Sparky (from the breaker) | 38 tiles = 6 moves, wading or bridge | **leave by turn 6** |
| Reinforcements | door → evac 18 tiles = 3 moves (bridge) | first threat to the evac on **turn 7** |

The best line above has about **1 turn of slack**. A squad that never touches the breaker and takes the bridge has almost none, and that difference is deliberate. If your evac costs an action after reaching the zone, every deadline above moves one move earlier.

### Pods and AI spec

| Pod | Where | Composition | Job | AI note |
|---|---|---|---|---|
| 1 | south platform, kiosk (18,18) | 2 troopers + engineer | first contact; guards the breaker | engineer goes for the breaker only under the rule above |
| 2 | north platform at car doors (16,5) | 3 (officer + 2) | guards hostage A | **must** be allowed to flank through dark water; if your AI never wades, the signature moment never happens |
| 3 | office front, sandbags (25,4) | 2 + heavy | guards hostage B | holds position; doesn't leave the north platform |
| Reinforcements | service door (32,14), end of turn 5 | 2 troopers | contest the bridge or the water | don't act on arrival; avoid live water |

---

## 4. Tuning knobs

- **Live water damage (3).** Tune it so one tick never kills a soldier at full health but two ticks wipe out a standard trooper.
- **Turn limit (8).** If playtests show no slack, move the office 3 tiles west before adding a turn.
- **Reinforcement turn (5).** Moving it to 4 makes the bridge choke overlap the car siege, which is much harder.
- **Engineer.** Taking him out of pod 1 makes the first wade free and safe. Keep him for normal difficulty and drop him on the easiest setting.

## 5. Playtest questions (most important first)

1. **The flip.** Do at least half of first-time players switch the power on while an enemy is in the water, without being prompted? Watch whether they leave someone at the breaker. If they don't, make the breaker's line of sight over the trench more obvious.
2. **Readable danger.** Is anyone hurt by live water they didn't expect on turns 1–2? If it happens even once, the hum, glow and path preview aren't strong enough.
3. **Route choice.** Do players split between the car, the bridge and the long wade? If more than 80% take one route, re-price the others.
4. **The Sparky's dilemma.** Which way do they go home on turn 6, and does the choice feel fair or forced?
5. **Clock.** Average evac turn, and how often players lose on turn 8 by a single move. Aim for a best case of turn 7.

---

### Appendix: verification

- **Grid format:** `grid_lint.py` with a custom legend passes. The grid is 34×20, one deploy anchor, 2 hostages, 3 pods, closed border.
- **Distances and sight:** `grid_paths.py` with power off (water costs 2) and power on (water impassable): every point connects in both states (PASS). The deploy-to-hostage-A, deadline and reinforcement figures above come from these runs, at 7 tiles per move.
- **Sightlines:** pods 2 and 3 can't see each other, and neither can the reinforcement door and the breaker. The breaker overlooks the car's south door and the west water but not the east water. The footbridge overlooks the east water.
- **Platform edge to the car door:** one move (7 tiles), checked with `--reach`.
- **Beat chart:** `beat_lint.py` passes (rest around peaks, new concepts, choice gaps).
- **Not modelled:** hit chances, cover direction, the bridge's height bonus, overwatch, AI behaviour, the effect of changing power state on pathing mid-turn, and the turn-by-turn plan. The plan is **hand-traced, not machine-verified**, and needs a paper playtest with tokens before it goes into the engine.

To re-check after changing move ranges, save the grid above (without the ruler) as `map.txt` and run these from the level-design skill folder:

```
python3 -I scripts/grid_paths.py map.txt --points "@HEBXR" --cost "#=x,F=x,T=x,~=2,h=2,^=2,S=1" --los-block "#FTS" --move 7   # power off
python3 -I scripts/grid_paths.py map.txt --points "@HEBXR" --cost "#=x,F=x,T=x,~=x,h=2,^=2,S=1" --los-block "#FTS" --move 7   # power on
```
