# Spirefall Ward: a castle district built around a fallen tower

## The idea

The cathedral's bell tower snapped and fell across the district. It now lies on its side across the Lower Ward like a 60 m stone tube, sloping from the market up to the cathedral close. Its stump still stands at the far end, and the boss sits on top of it. You cross the district by walking along the fallen tower, then inside it, then underneath it. At the end you climb the standing stump: the same building, but upright.

**Signature moment** (what a player tells a friend): *"I dropped through a window into the fallen tower and walked on its walls with the staircase running over my head. Later I came out at the top end, kicked a wedge, and the giant bell rolled all the way down inside the tower, smashed through every floor and burst out into the market where I'd started."*

- **Promise:** the very first view from the entrance bonfire shows the fallen tower lying across the ward, the stump, and the boss on the break.
- **How the idea develops:** walk on its side like a bridge → drop inside and walk on its walls → the fallen bell blocks the way, so you leave through a crack in its underside into the hall it crushed → from the far end, roll the bell down the tube to turn it into a shortcut → climb the upright stump, where you recognise the same floors and stairs you walked sideways. The idea is retired at the boss.
- **Failure mode and countermeasure:** this kind of idea tends to disorient players inside rotated architecture. Countermeasures: the tower only ever slopes one way (uphill = toward the boss); its windows always frame the stump or the market, so you always know which end you're facing; and the stump is visible from every outdoor space.
- **Runners-up I considered and folded in:** "enemies show you the drops" (a dog leaps down a ledge before you need to; a hollow stands on a beam you can drop to) became part of the guidance. "Soft materials mark safe falls" became the drop language. A cistern you refill so that lethal drops become survivable was cut as too systemic for a 25-minute area.
- **Nearest familiar thing:** toppled towers in FromSoftware open worlds, which you mostly walk *up* as ramps. The difference here is that the inside is the level, and the stump replays the same building upright.

## Metrics I designed to

Your numbers: capsule radius 42 cm (W = 0.84 m), height 180 cm, survive ≤ 8 m, heavy damage 8–15 m, death above 15 m. You didn't give jump numbers, so these are **assumed; measure them in a gym before blocking out**: running jump 3.0 m flat with a 0.9 m apex, sprint jump 4.2 m with a 1.0 m apex, no mantle, ladders only. Falls are measured from the jump apex.

| Band | Height | Used for | How it reads |
|---|---|---|---|
| Free | ≤ 0.9 m | steps, curbs | you can jump back up |
| Committed (safe, one-way) | 3.0–6.9 m | every intended drop on the main path and the secrets | broken lip of rubble at the take-off; landing lit and inside downward camera pitch; landing is timber roof or rubble mound |
| Costly (heavy damage) | 9–13.5 m | only what a missed jump costs on optional or skill bits | landing visible, with corpses and debris on it |
| Lethal | ≥ 16.5 m | the canal, the gorge, outside the stump | no visible bottom (canal shadow, gorge fog) or an intact parapet |

No authored drop sits between 7.2 and 8.8 m or between 13.5 and 16.5 m (±10% around your thresholds), so players never have to guess which side of a threshold a fall is on. Drops that look alike behave alike.

Other sizes: main streets and the tube interior are 6 m wide (7 W, enough for camera arms in combat); ladders, stair runs and ledges are ≥ 1.5 m (1.8 W); the one walked ledge (the corbel) is 1.2 m and is optional. Storeys are 6 m. Ramps are ≤ 20°, which keeps them out of the 30–45° dead zone under Unreal's ~44.8° walkable limit.

## Layout

Datum: Lower Ward street = 0 m (in Unreal, Z = 0). X runs east (toward the boss); 1 character = 5 m.

```
 PLAN (north up)                x: 0        50        100       150
                                   |         |         |         |
 y 90  ##W   Market Terraces (+6)                       Close (+12) ...
 y 70  ##W   [MT]  roofs   [LL]                          [CL] ladder S4
 y 50  ##W      \stairs                     ######### cloister roof (+18) ####
 y 40 BF1W        \                [CH]      [SA]BF2  #                      #
 y 30 gorge W  [BM]<=crown=[====fallen tower====]=[STUMP]#    BELL YARD       #
 y 20  ##W   hoist S1     canal    [Guildhall 0 m]  +12  #   boss arena +12   #
 y 10  ##W                                                ########################
      W = outer wall-walk (+12)   ==== tower: crown end x=50 (top 7.5 m) -> base x=110 (top 19.5 m)
```

```
 SECTION A-A along the tower (looking north), heights in m, not to scale
 +30.5                                                   [crown nest H4]
 +24                                                     [stump +24]--roof slope--> cloister +18
 +19.5                                    spine top ____/|        \                 | drop 6
 +12  BF1 wall-walk               ______/  base end      |  stump  |  BF2           v
 +10.7         W2 window drop ___/  TUBE (walk on wall)  |  +12/18 |  Bell Yard +12
 +6   terraces   ___/  4.75 ↓       bell wedge ↓crack 4.85
 +0   Bell Market /crown ramp 20°   tie-beam +5.3 ↓5.3   Guildhall 0 ── rubble ramp +6 ── ladder 6 ↑ BF2
 -4                     canal (lethal from the spine: 17 m+)
```

### Topology

Checked with `graph_check.py`: goal reachable, all 16 spaces reachable, no softlocks, 8 loops, every one-way edge has a way home.

```mermaid
flowchart LR
    BF1["Barbican Lantern BF1<br/>rest · 1 · +12"] ==> WW["Wall-walk, broken stair<br/>2 · +12"]
    WW -.->|"↓drop 4.5m(one-way)"| MT["Market Terraces<br/>combat · 4 · +6"]
    WW -.->|"↓drop 3m(one-way)"| LL["Lamplighter's Loft H1<br/>secret · +7.5"]
    LL -.->|"one-way door"| MT
    MT ==> BM["Bell Market (tower's point)<br/>2 · 0"]
    BM -->|"⇅hoist shortcut S1"| BF1
    BM ==>|"↑crown ramp"| SP["Spine walk<br/>2 · +8 to +11"]
    SP -.->|"↓drop 3.5m corbel"| CH["Chandler's attic H2<br/>secret · +8"]
    CH -.->|"one-way door"| BM
    SP -.->|"↓window 4.75m(one-way)"| TU["Tube interior<br/>combat · 4 · +4 to +10"]
    TU ==> BW["Bell wedge, floor crack<br/>2 · +10"]
    BW -.->|"↓4.85m + 5.3m(one-way)"| GH["Guildhall<br/>combat · 4 · 0"]
    BW -.->|"↓4.85m"| RF["Rafters H3<br/>secret · +5.3"]
    RF -.->|"↓5.3m"| GH
    GH -->|"shortcut S2: door barred inside"| BM
    GH ==>|"↑ramp + ladder 6m"| SA["Sacristy BF2<br/>rest · 1 · +12"]
    SA -->|"shortcut S3: bell roll"| BM
    SA ==> ST["Stump climb<br/>4 · +12 to +24"]
    ST -->|"↑ladder"| CN["Crown nest H4<br/>secret · +30.5"]
    ST ==> CR["Cloister roof<br/>preview · 1 · +18"]
    CR -->|"shortcut S4: kick-down ladder"| SA
    CR -.->|"↓drop 6m(one-way)"| YD["Bell Yard<br/>BOSS · 5 · +12"]
    BF1 -. vista .- CN
    MT -. vista .- CH
    classDef crit stroke-width:3px
    class BF1,WW,MT,BM,SP,TU,BW,GH,SA,ST,CR,YD crit
```

## The walk, space by space

| # | Space | What happens | Vertical role | Return trip changes |
|---|---|---|---|---|
| 1 | **Barbican Lantern (BF1)**, +12 | Bonfire on the outer wall. The gate arch frames the whole ward: fallen tower, stump, and the boss silhouette on the break. | Survey and promise | The hoist arrives here (S1) |
| 2 | **Wall-walk**, +12 | One lone hollow. The stair down has collapsed: a 4.5 m drop onto a lit timber stall roof is the only way on. A dog leaps down a similar edge just before you reach it. This teaches the safe-drop language, 30 s from the bonfire. | Teaches committed drops | — |
| 3 | **Market Terraces**, +6 | 5 hollows, 1 archer on a terrace roof, 1 dog. Two ways down: the stairs (shield-hollow guards them) or a roof-hop and 4.5 m drop behind the group. Looking east across the ward, a glint sits on a ledge along the tower's flank (vantage for H2). | High/low choice; flank drop | Empty after a rest except for the archer |
| 4 | **Bell Market**, 0 | The tower's pyramid point lies smashed in the plaza. 2 dogs. A counterweight hoist in the wall is chained from this side: pull it and you ride up to BF1 (S1). You were right under the bonfire. | Loopback | S2, S3 and H2 all exit here: it becomes the district's crossroads |
| 5 | **Spine walk**, +7.5 → +11.5 | Walk up the pyramid point (a 20° ramp) onto the tower's side and along it like a bridge. The windows in the floor are grated, and through them you see the interior below. Houses' roofs are 3–6.5 m below each side (committed: stepping off just puts you back in the streets). The spine breaks off at x = 70 in a 6 m+ gap that is clearly impossible. | Idea, introduce | — |
| 6 | **Window W2 → the tube**, +4 → +10 | The one open window has daylight falling on a rubble mound 4.75 m below. Inside, you walk on the wall. The storey floors are now walls, crossed through their old stair hatches, and the stair flights run along the ceiling. 3 hollows plus 1 ambusher whose legs show under a hatch. Side lancets frame the canal far below and the stump ahead. | Idea, develop | The bell roll (S3) smashes the hatch walls, so the tube becomes one open 60 m ramp |
| 7 | **Bell wedge**, +10 | The great bell has slid down and jammed the tube. Striking it rings it, but it won't move from this side. Torchlight and voices come up through a crack in the floor beside it. Below, a hollow stands on a tie-beam, and a corpse lies at the crack's edge. Drop 4.85 m onto the beam. | Idea, twist (out through the underside) | From the far end, this is the bell you kick |
| 8 | **Guildhall**, 0 | The tower's underside forms the ceiling of the hall it crushed. 1 armoured bell-founder and 3 hollows. Either drop straight to the floor (5.3 m) or walk the beam to the minstrels' gallery (H3: item, and a 5.3 m plunge onto the founder). Unbar the front doors to the street (S2). | Ambush from height | S2 links it to the Bell Market |
| 9 | **Sacristy (BF2)**, +12 | Rubble ramp up to +6, then a 6 m ladder. The bonfire sits on high ground. To your left is the tower's open base end, where the bell's back and a timber chock face you. Kicking the chock is S3. | Climb up; loopback offer | — |
| 10 | **Stump climb**, +12 → +24 | The same floors and stairs, now upright. +18 is half collapsed. The east stair ends at +20.5, so jump 1.75 m onto the fallen bell-frame beam, then 1.65 m to the west landing (70% and 66% of the jump; a miss is a 9 m costly fall to the ground floor). 2 bell-ringer knights and 1 archer. Windows look straight down the fallen half you walked. A ladder at +24 leads to the optional crown (H4). | Idea, conclude; ascent | — |
| 11 | **Cloister roof**, +18 | Exit through a breach and walk down the collapsed roof to the gallery. The whole arena is visible. Kick down the ladder to the Close beside BF2 (S4). The roof slope lands you next to the ladder, before the drop. | Look-down survey before the boss | Becomes the boss run-back |
| 12 | **Bell Yard: the Bell-Warden** | Drop 6 m into a 40 × 38 m yard. The boss leaps down from the stump to meet you. | Commitment | Yard gate opens to BF2 after the kill |

### Hidden vertical routes (the Elden Ring-style ones)

Each one has the goal visible from somewhere before you find the path, a single take-off cue (broken masonry), a committed drop at worst, its reward at the end, and a loop back. None of them blocks the ending.

| Route | Seen from | Take-off cue | Path | Reward | Loop back |
|---|---|---|---|---|---|
| **H1 Lamplighter's Loft** (drop down) | Terraces, looking up at the wall: a corpse on a roof ridge | Broken merlon on the wall-walk | 3 m drop to the roof ridge, walk it, 1.5 m drop to a back balcony | Early upgrade material | One-way door onto the Terraces |
| **H2 Chandler's attic** (drop down, then jump) | Terraces (glint on the tower's flank) and the spine's north edge | Broken corbel bracket | 3.5 m drop onto the corbel ledge (1.2 m wide, rises with the tower), walk 15 m, jump 2.55 m to a dormer balcony (69%). A miss lands on a shed roof 4.4 m below. Experts can sprint-jump straight from the spine's end (79%). | Weapon or talisman | Attic stair to the street, then the Bell Market |
| **H3 Guildhall rafters** (stay high) | The crack, beat 7 | The tie-beam you land on | Walk the beam to the minstrels' gallery | Item, plus a plunge opener on the founder | Drop to the hall |
| **H4 Crown nest** (climb up) | BF1 (the boss's perch silhouette) and the cloister roof | Ladder remnant at +24 | Ladder to the +30 bell-chamber ledge, jump 1.65 m (55%) onto a bell beam, jump 2.0 m (80%, the one skill jump) to the crown parapet. A miss drops you 6.5 m back onto the +24 floor. | Best item in the area, the boss's nest (lore), a view back over the whole district to BF1 | Drop back into the tower |

### Shortcuts

| Id | Link | Opens from | Effect |
|---|---|---|---|
| S1 | Bell Market ⇅ BF1 (hoist, 12 m, about 10 s) | below | First loop at about minute 6 |
| S2 | Guildhall → Bell Market (barred doors) | inside | BF1 to the Guildhall in about 40 s |
| S3 | Sacristy ⇄ Bell Market (bell roll through the tube) | the Close end | The signature moment; BF2 to BF1 in about 35 s |
| S4 | Cloister roof ⇄ Close (kick-down ladder) | top | Boss run-back from BF2 is about 25 s, with no enemies |

**About BF2:** you asked for one bonfire at the entrance. I added a second at the Sacristy because without it a 25-minute area puts the boss about 2 minutes from BF1. If you want a strict one-bonfire area in the Dark Souls style, cut BF2: with S1, S3 and S4 open, the run-back from BF1 is hoist → tube → ladder → drop, about 55 s, which is what those shortcuts are for.

## The boss arena

**Bell Yard:** 40 × 38 m, flat floor at +12, with no camera-trap corners (the corners are chamfered). The boss's reach is assumed at 7 m and the player's roll at 3.5 m, so the arena radius is at least 7 + 3 × 3.5 + 1.5 m of camera room = 19 m. A cloister gallery runs around it at +18, reached by two rubble ramps on the north and south sides: a 6 m committed drop back down from anywhere, the same drop you made to enter.

- **Phase 1:** the boss fights on the floor. The gallery is a place to reset at a cost (the ramps take time).
- **Phase 2 (about 50%):** the boss climbs onto the gallery and leaps down at you. Every leap shows its landing as a ground shadow at eye level. When it lands below you, dropping onto it is the payoff (a plunging attack if your kit has one; otherwise just a fast repositioning).
- **What it tests:** reading heights and committing to drops, which the district taught from beat 2 on.

Lethal edges: none inside the arena. The yard wall is solid.

## Beat chart (first-time critical path, about 26 min)

Optional routes H1–H4 add roughly 6–8 minutes for an explorer.

| # | Beat | Mechanic (stage) | Intensity | New concepts | Choice | Exp. deaths | Replay cost (s) | Checkpoint | Duration |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Barbican vista | promise | 1 | – | y | 0 | 0 | BF1 | 0:45 |
| 2 | Broken stair drop | drop language (teach) | 2 | safe-drop language | y | 0.1 | 15 | | 1:30 |
| 3 | Market Terraces | high/low routes | 4 | – | y | 1 | 40 | | 3:00 |
| 4 | Bell Market, hoist S1 | shortcut | 2 | – | y | 0.3 | 30 | | 1:30 |
| 5 | Spine walk | idea: introduce | 2 | walk the fallen tower | y | 0.3 | 35 | | 2:00 |
| 6 | Tube interior | idea: develop | 4 | – | y | 1 | 45 | | 3:00 |
| 7 | Bell wedge, crack | idea: twist | 2 | – | y | 0 | 0 | | 1:00 |
| 8 | Guildhall | rafters or floor | 4 | – | y | 0.7 | 65 | | 3:00 |
| 9 | Sacristy BF2 | climb; bell-roll offer | 1 | – | y | 0 | 0 | BF2 | 1:30 |
| 10 | Stump climb | idea: conclude | 4 | – | y | 1 | 20 | | 3:00 |
| 11 | Cloister roof, S4 | rest, survey | 1 | – | y | 0 | 0 | | 1:00 |
| 12 | Bell-Warden | boss | 5 | – | y | 3 | 25 | | 4:00 |
| 13 | Yard gate to BF2 | cool-down | 1 | – | y | 0 | 0 | | 0:45 |

## Build notes (what art must not change)

- Keep all four drop bands distinct in material and light. Safe drops always have a broken lip and a lit landing. Lethal edges always have fog, darkness or a parapet.
- Only window W2 is open on the spine. The other windows are grated: open ones would look like the same safe drop but lead nowhere useful.
- The stump must stay visible from every outdoor space. The bell, the chock and the crack all need light sources.
- Fixed numbers for blockout: the tower is 7.5 m square with 0.75 m walls, sloping 11.3°; the 6 m storeys repeat in the stump; the stump beam gaps are 1.75 and 1.65 m.
- Author nav links for every enemy drop (the dog in beat 2, the beam hollow in beat 7) and for the boss's gallery leaps.
- Flag the long downward views into the tube and down the stump for occlusion and streaming review.
- The bell roll is a scripted chaos or animation event. Make it play the same every time and give the player a second of camera on it, and test it with enemies still alive in the tube (they should be crushed).
- Accessibility hooks: a ledge-guard volume along the corbel (H2) and the stump beams, a nav-assist goal per beat, and second-channel audio on the crack (voices) and the chock (creak). The bell roll and the boss's leaps should be audited for screen-shake and flash.

## Playtest questions (most important first)

1. **Does the idea land?** At least 6 of 8 first-time players should say, unprompted, that the stump is "the same tower" while climbing it. Watch whether they look out the windows at the fallen half.
2. **Is the bell kick found?** At least 70% of players should kick the chock within 2 minutes of resting at BF2. If not, add a second cue, such as rats fleeing down the tube or a creak loop.
3. **Is the crack read?** At beat 7, players should find the way down in under 60 s. Count how many strike the bell first: that is fine, as long as it is followed by looking down.
4. **Are the hidden routes noticed?** H2's glint should be seen from the Terraces by at least half of players. H4 is meant to be rare: about 25% is the target.
5. **Does the drop language hold?** Nobody should die on a drop they believed was safe. Count hesitations at edges in the 3–6.9 m band.
6. **Where do deaths cluster?** Expect them at the Terraces, the tube and the boss; anywhere else is a problem. Re-check replay cost if the Guildhall goes above 1 death per player.

---
**Checks run** (in the level-design skill's checker scripts):
- **Topology:** goal reachable, 16 of 16 spaces reachable, no softlocks, 8 loops.
- **Stump climb + crown + arena drop:** passes. The hardest required jump is 70% of the running jump; the optional crown jump is 80%. Tier estimate: 2 (Easy).
- **Market → tube → Guildhall → BF2:** passes. All drops are committed (4.75 / 4.85 / 5.3 m); the only costly fall is a miss at the crack (10.15 m).
- **H2 corbel detour:** passes. Hardest jump 69%. The intended expert skip is 79%. Its catch roof was raised once so a miss stays clear of your 8 m threshold.
- **Beat chart (Souls-like settings):** passes (rest around peaks, replay budget, checkpoint coverage, choice gaps).
- **Not modelled:** the jump numbers themselves (assumed), the camera inside the 6 m tube, hoist timing, the bell-roll physics, and any combat difficulty. All of these need a blockout playtest.
