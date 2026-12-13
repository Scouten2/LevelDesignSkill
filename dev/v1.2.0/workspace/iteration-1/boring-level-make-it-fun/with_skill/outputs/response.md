# Level 4 "The Aqueduct": what's wrong and what to change

**Short version:** Level 4 doesn't have an idea of its own. It's set in a giant water machine, but the water stays off until the final cutscene. Your engine already supports raising and lowering water through sluice gates, and the level never uses it. My proposal is to make **the water level itself the mechanic**. The player opens sluices with the whip (or with an arrow when a sluice is out of whip range). Raising or lowering the water opens routes, lifts floating scaffolding and sweeps enemies away. Each of your three identical rooms becomes a different use of that one idea, and the level ends in a fight where you flood a cistern tier by tier.

**The moment we want players to describe afterwards:** *"I was on a wooden platform at the bottom of this huge cistern. I whipped a sluice open, the water came in, washed the guys on the floor away and lifted me up to the archers' level. I did that three times until I was floating at the door to the valve."*

This uses no new player abilities and keeps your art kit (sluice gates, channels, scaffolding, arches). It also keeps the three 25 × 25 m room footprints and the ending in the valve room. It fits in two weeks if you build the risky part first (schedule below).

---

## The 3 problems, in order of impact

### 1. The setting is just scenery, so the whip has nothing to do
- **Evidence:** players never see water before the final cutscene. The whip is used twice, on a lever and a valve that are each 4 m away and straight in front of the player, so there's nothing to aim at or decide. The sluice system is "scripted, already supported" and unused.
- **Player impact:** "Doesn't feel like an aqueduct." 7 of 8 players used the whip only where they were forced to. Their newest ability (unlocked in level 3) goes unused in the level it should be showing off.
- **Fix:** make the water level the thing the player changes. Use the whip on sluices and on enemies near flowing water, and arrows on sluices beyond whip range. Details in the redesign below.
- **Cost:** medium. Mostly placing sluices and re-scripting existing water volumes. One small code question is listed under Assumptions.

### 2. The same room three times, and each fight has only one answer
- **Evidence:** Rooms 1–3 use the same flat 25 × 25 m mesh. Only the enemy count changes (4, then 6, then 6). The archers stand on the same floor as you, so walking up and hitting them always beats shooting them. 6 of 8 players never used the bow. Average deaths were 0.6, almost all in Room 3, which is just the biggest crowd.
- **Player impact:** "Felt like the same room three times." Nothing in the space makes players think or move. Height, range and the new shield bearer are all available and unused.
- **Fix:** keep the footprints and give each room a different job: (1) **a channel of flowing water** you pull enemies into, (2) **two floors** with archers out of whip range and a sluice that floods the lower floor, (3) **the rising cistern**. Introduce the shield bearer alone first, then combine.
- **Cost:** medium (rebuild the interior geometry inside existing footprints, then re-place enemies).

### 3. A chain of single doors with no goal in sight and no choices
- **Evidence:** I checked your layout with the skill's beat-chart and room-graph scripts (output in the appendix). From my estimated beat times, there's **no real choice anywhere in the ~15.5 min run**. The layout has **no loops**, and its only side path is a dead end. 3 of 8 players were lost in corridor C because the valve and reservoir are never visible. The side branch rewards 5 arrows for a weapon nobody uses, then makes you walk 40 m back. The 8 s gate is a forced wait.
- **Worth knowing:** the corridors add up to about 280 m, which is roughly 47 s at 6 m/s. Their length isn't the problem. **They have no view and no decision.** Making them shorter won't fix the "corridor" feeling, and it won't recover the 2 extra minutes either. My guess is that time goes into the three rooms and the wandering in corridor C. Check your per-room timings to confirm.
- **Fix:** show the goal from the first second and keep it in view at every rest beat. Add two real route choices and turn the dead end into a lookout with a shortcut back into the route. Cut the forced gate wait.
- **Cost:** cheap to medium.

**What already works, so keep it:** deaths are low and cluster at the end, which is the right shape. The level reads clearly (nobody got stuck on a mechanic). It ends on a cutscene payoff. The pacing between rooms and corridors is already sound; this redesign changes what happens inside it.

---

## The redesign

### The idea
| | |
|---|---|
| **Core idea** | You control the water level, and the water level changes the level: it opens routes, lifts platforms and sweeps enemies away. |
| **Grows from** | The water-whip (pulls levers and enemies within 10 m), the bow (reaches past 10 m) and your existing sluice and water-level scripting. |
| **Promise** | From the first terrace you can see the valve tower and the reservoir, with water leaking down its face. |
| **Rules that never change** | 1) Water only moves when a sluice opens, never by surprise: 2 s of creaking, then about 6 s of rising or falling. 2) Moving water sweeps away anyone standing in it, enemies and you alike. 3) Sluice handles you can whip all look the same, and every sluice beyond whip range hangs from a visible rope and counterweight. |
| **How it could go wrong** | Players stop tracking what state the water is in, or flooding makes every fight trivial. |
| **Countermeasure** | Every sluice's effect happens in front of the player's camera. Flooding only clears the floor that goes under; enemies above the waterline are safe, and new waves come in at the higher floors. |
| **Retire** | The valve closes it out. The final cutscene follows water through every space you crossed. |

Runners-up I considered and rejected: *timed water surges along a channel you dash between* (a good traversal beat, but it doesn't change any of the fights), and *the whole level on top of the aqueduct span as one long vista* (I kept it as the rest beats and the bridge in beat 7).

### Layout (topology)

```mermaid
flowchart LR
  E["1 Aqueduct Terrace · rest · F2"] --> T["2 Dry Channel · teach · F2→F3"] --> Y["3 Mill Race · fight · F3"] --> A["4 Arcade · rest/teach · F3"] --> K["5 Lock Chamber · choice · F3"]
  K -->|"drain"| KL["Culvert · low route · F1"] --> S["6 Spillway · fight · F1/F2"]
  K -->|"fill"| KH["Scaffold top · high route · F4"] --> S
  A -->|"↑climb (optional)"| O["Overlook · arrows + view · F5"]
  O -.->|"↓drop 3 m"| KH
  S --> D["7 Aqueduct Span · rest · F2"] --> C["8 Cistern · crescendo · F0→F3"] --> V["9 Valve room · payoff · F3"]
  E -. vista .- V
```
Critical path: 1 → 2 → 3 → 4 → 5 → (culvert *or* scaffold) → 6 → 7 → 8 → 9. Loops: 2. Dead ends: none.

### Space by space

All dimensions come from your character: 6 m/s run, 1.2 m jump height, 3 m jump length, 10 m whip range. Here's what they mean in practice:
- Gaps meant to look unjumpable are ≥ 5 m (167% of the jump). Ledges meant to look unreachable are ≥ 3 m high (2.5 × jump height).
- Whip targets on the main route sit at 6–8 m (60–80% of range).
- Sluices meant to be out of whip range sit ≥ 14 m away (140%), so the player reads them as arrow targets.
- Walkways are at least 6 m wide (2 × jump length). Your current corridors are 3 m, which is tight for a third-person camera.

| # | Space (replaces) | What happens | Key numbers | Cost |
|---|---|---|---|---|
| 1 | **Aqueduct Terrace** (entrance hall) | The hall opens onto a terrace on top of the aqueduct. The valve tower stands about 300 m away at the far end, with a thin waterfall running down its face (movement and sound draw the eye). A dry channel at your feet leads toward it. Shorten the NPC cutscene to a ≤ 15 s line delivered while the player walks. | Tower framed at eye level, inside default camera pitch | Cheap |
| 2 | **Dry Channel** (corridor A + lever room) | Walk down the dry channel. It ends at a lock basin with a 3 m wall and a floating scaffold sitting low in the water. A whip handle on a small sluice is 8 m away across a 5 m gap. Whip it: water pours in for 6 s, the scaffold rises 3 m and becomes the step up to the exit. No enemies, and this is the only way out, so everyone learns the water rule safely. | Channel 6 m wide, 40 m long; exit ledge 3 m (unjumpable); handle 8 m | Cheap–medium |
| 3 | **Mill Race** (Room 1) | Same 25 × 25 m footprint. A 4 m wide channel of fast water crosses it; you stand on the near bank and two 2 m footbridges, 12 m apart, lead across. First, a single grunt patrols the far bank, unaware and about 7 m from you. Whip him: the pull drags him across the current, which sweeps him into an outflow grate. Then 3 grunts come out of a door on the far bank and cross the footbridges. Pull them off mid-crossing, or fight them on your bank. | Channel 4 m (no one can jump it); footbridges are the only crossings | Medium |
| 4 | **Arcade** (corridor B) | A 40 m open-sided arcade along the aqueduct's flank, with the tower framed through the arches (rest beat). The exit gate is held shut by a counterweight on a rope 14 m away and about 5 m up, past whip range. Shoot the rope with an arrow: the gate drops open with a rush of water. An arrow rack at the entrance refills to 12, so no one gets stuck. **Option:** marked climbing ledges up an arch pier lead to the Overlook. | Rope at 14 m horizontal, ~20° up (within normal camera pitch) | Cheap–medium |
| – | **Overlook** (the dead-end side branch) | An 8 m high walkway with 5 arrows and a view down into the Lock Chamber and toward the Spillway's archers. A 3 m one-way drop lands on the Lock Chamber's high route. It replaces the walk-back with a shortcut and something to plan from. | Drop ≤ 3 m (check against your fall-damage height) | Cheap |
| 5 | **Lock Chamber** (corridor C + 8 s gate) | A 25 × 15 m basin, 6 m deep and half full. Your shield bearer appears here for the first time, **alone**, on the stairs by the water: its shield blocks attacks from the front, and the water next to it is the hint for how to beat it. Then the choice. Whip the **drain** sluice and the water drops, uncovering a culvert door on the basin floor (low route). Whip the **fill** sluice and the scaffold floats up to a door 6 m up (high route). Both handles stay usable, so the player can switch. | Handles 7 m from the entry ledge, one at each end | Medium |
| 6 | **Spillway** (Room 2) | Same footprint, now on two floors: a 25 × 16 m lower floor and a 25 × 9 m upper ledge 4 m above it, connected by two marked climbs and a scaffold ramp (so it loops). Upstairs: 2 archers. Downstairs: 3 grunts and 1 shield bearer. The **low route** comes out of the culvert in a corner under the ledge, hidden from the enemies, so you get to open the fight. The **high route** comes out behind the archers, close enough to whip them off the ledge. A flush chute above the upper ledge hangs from a rope; shoot it and a 6 s surge sweeps the lower floor clear, including you if you're standing there. | Archers 12–18 m from the culvert exit (bow range, not whip range); 4 arrows on the ledge | Medium |
| 7 | **Aqueduct Span** (corridor D) | A 40 m open bridge on top of the aqueduct. The tower is dead ahead and noticeably bigger now. Rest and checkpoint. | 6 m wide | Cheap |
| 8 | **Cistern** (Room 3) | Same footprint, 12 m deep. Take the stairs down to the floor onto an 8 × 8 m wooden scaffold floating in 0.5 m of water. The cistern has three levels above the floor, at +4, +8 and +12 m (the valve door). Open the **east and west whip sluices in either order**; each raises the water 4 m and the platform with it. Whatever is on the floor going under is swept away, and the next floor's ledges come within reach. The **rope sluice** on the north wall only has a clear line of fire from +8 m; shoot it to rise to +12 m and dock at the valve door. Waves: floor = 4 grunts + 1 shield bearer; +4 m = 2 archers on ledges + 2 grunts who jump onto the platform; +8 m = 2 shield bearers + 2 archers. Checkpoint at every rise. If the player is caught on a floor that floods, they're swept to a grate and put back on the platform with minor damage. | Whip handles 7.5 m from the platform edge; rope ~15 m away | Expensive (the big one; build it first) |
| 9 | **Valve room** | The valve is on the reservoir tower, 8 m away across open water, not 4 m in front of you. Whip it. The existing cutscene, re-cut, follows the water down through the Cistern, the Spillway chute, the Mill Race and the Dry Channel, past the terrace where you started. | Valve at 8 m | Cheap–medium (reuses existing spaces) |

How the idea develops: **teach** (a scaffold lift with no threat) → **develop** (current as a weapon; a sluice at range; choosing a state) → **combine** (two floors plus the flush chute plus every enemy type) → **crescendo** (three rises under pressure) → **retire** (the valve).

### Beat chart (new)

| # | Beat | Intensity | New concept | Choice | Exp. deaths | Replay cost (s) | Checkpoint | Duration |
|---|---|---|---|---|---|---|---|---|
| 1 | Terrace vista | 1 | – | n | 0 | 0 | CP1 | 0:45 |
| 2 | Dry Channel lift | 2 | water level | n | 0 | 0 | | 1:00 |
| 3 | Mill Race | 3 | pull into current | y (pull vs melee, which bridge) | 0.1 | 10 | CP2 | 2:30 |
| 4 | Arcade + Overlook option | 1 | rope sluice | y (climb or not) | 0 | 0 | | 1:15 |
| 5 | Lock Chamber | 2 | shield bearer (alone) | y (drain or fill) | 0.05 | 10 | CP3 | 1:00 |
| 6 | Spillway | 4 | – | y (route, flush or fight) | 0.4 | 20 | | 3:00 |
| 7 | Aqueduct Span | 1 | – | n | 0 | 0 | CP4 | 0:30 |
| 8 | Cistern | 5 | – | y (sluice order, flood or fight) | 1.2 | 15 | CP5 + per rise | 4:00 |
| 9 | Valve | 1 | – | n | 0 | 0 | | 0:45 |

Estimated total is **14:45**, against your 15:00 target. The longest stretch without a choice is the 1:45 opening, down from the whole level.

---

## Two-week plan (build the riskiest part first)

| Days | Build | Why in this order |
|---|---|---|
| 1–2 | **Proof:** the Dry Channel lift plus the Mill Race channel in greybox. Hand it to two people who haven't seen it. | If pulling enemies into the current and the rising scaffold don't read in grey, nothing else matters. Change course now, not in week 2. |
| 3–5 | **Cistern** (rises, waves, a checkpoint per rise, the rescue when a player gets caught in the flood) | It's the payoff and the most scripting. It needs the most iteration time. |
| 6–7 | **Lock Chamber** (both routes) + **Spillway** two floors + flush chute | Reuses the sluice and flush logic from the Cistern. |
| 8 | Terrace vista, Arcade rope sluice, Overlook, Span; cut the corridors and the 8 s gate | Mostly geometry and sightlines; cheap once the system exists. |
| 9 | Full playtest with 6–8 **new** players (not the original 8) | See hypotheses below. |
| 10 | Fix the top 3 findings; write the art-pass protection list (below) | |

**If you fall behind, cut in this order:** the Overlook (put 5 arrows on the Spillway ledge instead), then the culvert route (keep only the fill route), then the third Cistern rise (two rises plus a final whip at the door). **Don't cut** the terrace vista, the Mill Race or the Cistern. Those three are what fix "boring", "corridor" and "doesn't feel like an aqueduct".

**If you only had two days**, the cheapest high-impact changes would be:
- the terrace vista with visible leaking water;
- a flowing channel with footbridges in Room 1;
- a 4 m upper ledge for Room 2's archers;
- turning the side branch into a lookout that drops you back onto the route;
- removing the gate wait.

**Art-pass protection list:**
- **Must not change in the art pass:** the whip-handle and rope-counterweight looks; tower sightlines from beats 1, 4 and 7; open water edges, no railings that look like cover; the 4 m channel width; platform-edge-to-handle distances.
- **Free to change:** arch dressing, scaffold detail, how the water looks (as long as its surface stays readable).

---

## Assumptions and things to check
- **Swimming:** I've assumed the player can't swim, so moving water sweeps you to the nearest bank or grate. That costs about 3–5 s and minor damage, not death. If players *can* swim, channels become routes rather than hazards. Tell me and I'll adjust beats 3 and 8.
- **One code question:** when a whip pull drags an enemy across a water volume, does it drop the enemy into the water? If physics doesn't already do that, you'll need a small script. It's the only new behaviour the design depends on.
- **Fall damage:** I kept every drop ≤ 3 m and the Spillway ledge at 4 m. Send me your damage height and I'll check both.
- **Shield bearer:** I've assumed the shield blocks attacks from the front, and the bearer can be hit from behind or swept away by water. If you want the whip to rip the shield away instead, that's an enemy-side tweak, not a new player ability.
- **Whip range feedback:** the design leans on "≤ 10 m means whip, beyond that means arrow". Check that the reticle or target highlight clearly shows when something is in range.

## What to test at the next playtest (most important first)
1. **Cistern:** asked "what was the most memorable moment?", ≥ 5 of 8 describe the rising platform without prompting, and ≥ 6 of 8 clear it within 2 attempts. *If not:* look for players who missed that the water rose (make the rise louder and slower) or who got stuck on one floor (add a third wave entrance).
2. **Mill Race:** ≥ 6 of 8 pull at least one grunt into the current without being prompted. *If not:* move the lone grunt closer (6 m) and put the outflow grate in plain view.
3. **Bow:** ≥ 6 of 8 shoot something other than the required rope (archers, flush chute). *If not:* push the archers further out of whip range.
4. **Orientation:** 0 of 8 ask "where am I going?", and the valve tower appears when players sketch the level from memory.
5. **Lock choice:** neither route is taken by more than 7 of 8 players. If all 8 pick one route, the other isn't readable.
6. **Overlook:** ≥ 3 of 8 take it, and nobody calls it pointless.
7. **Length:** median run is 13–16 min. Log enter and exit times per beat so you can see where the minutes go.

---

<details><summary>Appendix: checks run</summary>

- **Current level, beat-chart check** (my beat-time estimates): FAIL. 930 s with no choice (limit 120 s); all three rooms have the same intensity and replay cost; corridors B and C are 3 flat beats in a row.
- **Current level, room-graph check:** goal reachable; 0 loops; 1 dead end (side branch).
- **Redesign, beat-chart check:** PASS on all 8 checks (rest around peaks, peak run, new concepts per beat, choice gaps, replay budget, peak vs replay, checkpoints, flat stretches).
- **Redesign, room-graph check:** goal reachable, 12/12 spaces reachable, no softlocks, no dead ends, 2 loops, 1 sightline (terrace to valve tower).
- **Not modelled by either script:** combat difficulty, how the water feels, whether a whip handle is noticed. Those are the playtest questions above.
- **Simulated playthrough:** I walked the redesign as a first-time player, an explorer, a speedrunner, a struggling player and a lost player. It led to four changes:
  - the shield bearer now appears alone in the Lock Chamber instead of in a crowd;
  - the Cistern's rope sluice can only be shot from +8 m, so speedrunners can't flood all three floors in a few seconds;
  - the Arcade has an arrow rack, so players who are out of arrows don't get stuck;
  - players caught in a flood are rescued to the platform rather than killed.
</details>
