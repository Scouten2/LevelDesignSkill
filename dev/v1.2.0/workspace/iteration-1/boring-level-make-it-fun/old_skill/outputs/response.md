# Level 4 "The Aqueduct": what's wrong and what to change

## The short version

Your playtesters are right, and "corridor" doesn't mean the corridors are too long. All the walking adds up to only about a minute (320 m at 6 m/s ≈ 53 s, plus the 8 s gate). The level feels like a corridor for three reasons:

- **It has no idea of its own.** The level's own mechanic is moving water with sluice gates, and the player never touches it. The water-whip just opens two doors from 4 m away.
- **The fights are the same fight three times.** Each one is a flat 25×25 m box with grunts that locks on entry. There's nothing to climb, jump, flank, shoot from or pull, so the bow and whip never get used.
- **It's a strict chain of single doors.** You never see the goal, the water or the outside, and you never make a choice. The one branch is a dead end with a pickup for a weapon nobody uses.

The fix is not more content. Give the level one concept, **"control the water"**, and carry it through teach, develop, twist and conclude. Rebuild the three boxes as three different spaces that use height and water. Open the walls so the valve tower is always in view. All of this fits your existing kit (arches, channels, stone platforms, scaffolding, sluice gates), your existing water scripting and your existing roster. It also brings the critical path to about 14½ minutes, under your 15-minute target.

---

## The three biggest problems

### 1. The level's mechanic is missing: it's an aqueduct you never interact with
- **Evidence:** you can raise and lower water, and nothing in the level uses it. The whip is used twice, both times as a key at 4 m (40% of its 10 m range) standing right in front of the door. No water is visible until the final cutscene. Nothing new is introduced anywhere: no mechanic, no enemy, no twist.
- **Player impact:** 7/8 players used the whip only on the lever and the valve. "Doesn't feel like an aqueduct." With nothing to learn, there's nothing to master, so it reads as filler between level 3 and level 5.
- **Fix:** make sluices the level's concept. Teach it safely (drain a channel to open the path), develop it (flood a channel mid-fight, then a two-channel puzzle), twist it (the enemy controls the water and turns it on you), conclude it (a final fight where you control two channels). Water should be visible from the first second.
- **Cost:** medium. It reuses scripted water and kit pieces, with re-scripting per room.

### 2. Three identical flat arenas: the bow and whip have nothing to act on
- **Evidence:** Rooms 1–3 share one mesh: 25×25 m, flat, doors lock, enemies on the floor. The only variation is the enemy count (4 → 4+2 → 6). Room 3 drops 6 melee grunts on the player at once in an open square, and almost all deaths happen there. The shield bearer is available and unused.
- **Player impact:** "Same room three times." The best play is to stand and combo, so the bow (6/8 never used it) and the whip-pull on enemies (unused) are never the better option. Room 3 is a crowd swarm, not a narrow win, and it is also where your 2-minute overrun most likely comes from (please send per-room times to confirm).
- **Fix:** give each arena a different shape, a different use of height, different water, and a different enemy mix (details below). Never have more than 3 melee chasers active at once, and use waves instead of one dump. Put archers on high ground the player can reach, shoot or whip them off. Introduce the shield bearer alone before mixing it in.
- **Cost:** medium. Geometry changes inside the same footprints, plus enemy placement.

### 3. A sealed chain with no landmark, no view and no choices
- **Evidence:** every connection is a single door or corridor. The valve and reservoir are never visible (3/8 asked "where am I going?" in Corridor C). There are no route choices anywhere on the critical path. The side branch is 40 m out and 40 m back for 5 arrows. The 8 s gate is a forced wait.
- **Player impact:** "Corridor." Nobody knows where they are going or why, and 2 players called the branch pointless.
- **Fix:**
  - Open the corridor walls to the valley with arches so the valve tower and dam are a constant landmark.
  - Shorten corridors A–D and turn them into rest beats with a view.
  - Turn the dead end into an optional loop that pays off three ways: arrows, a vista, and a flanking entrance into the next fight.
  - Replace the slow gate with one the player opens.
- **Cost:** cheap to medium. Opening walls and building a greybox tower silhouette is the cheapest high-impact change in this list, so do it first.

---

## The redesign

### Topology (critical path in bold boxes; F = floor plane)

```mermaid
flowchart LR
    E["1 Entrance hall<br/>vista · 1 · F0"] ==> CH["2 Flooded channel<br/>teach · 1 · F0/F-1"]
    E -. vista .- VR
    CH ==> SY["3 Sluice Yard<br/>combat · 3 · F-1/F0/F1"]
    SY ==> AW["4 Arch walk<br/>rest · 1 · F0"]
    AW ==> TS["5 Twin Sluices<br/>puzzle · 2 · F-1/F0"]
    TS ==> SP["6 The Span<br/>shield intro · 3 · F2"]
    SP -. vista .- TW
    SP -->|"↓ladder 6m"| UA["7 Under the Arches<br/>optional · 2 · F1"]
    UA -->|"↑ladder, flank door"| SW
    SP ==> GH["8 Gatehouse<br/>vantage · 1 · F2"]
    GH ==> SW["9 Spillway<br/>combat · 4 · F0/F1"]
    SW ==> TW["10 Tower stair<br/>rest · 1 · F1→F3"]
    TW ==> DC["11 Dam Crest<br/>combat · 5 · F3/F4"]
    DC ==> VR["12 Valve room<br/>end · 1 · F3"]
    classDef crit stroke-width:3px
    class E,CH,SY,AW,TS,SP,GH,SW,TW,DC,VR crit
```

The level now climbs. It starts at valley level and ends on the dam crest, so the player can feel the ascent toward a goal they've seen since the first room.

### Beat chart (proposed)

| # | Beat | Mechanic (stage) | Intensity | New concepts | Choice | Exp. deaths | Replay cost (s) | Checkpoint | Duration |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Entrance hall, valve tower vista | look | 1 | – | n | 0 | 0 | CP1 | 0:40 |
| 2 | Flooded channel: whip sluice to drain | sluice (teach) | 1 | sluice moves water | n | 0 | 0 | | 1:00 |
| 3 | Sluice Yard fight | sluice (develop, combat) | 3 | – | y | 0.1 | 20 | CP2 | 2:15 |
| 4 | Arch walk, tower in view | rest | 1 | – | n | 0 | 0 | | 0:30 |
| 5 | Twin Sluices puzzle | sluice (develop, think) | 2 | linked channels | y | 0 | 0 | | 1:45 |
| 6 | The Span: shield bearer alone | whip-pull / roll | 3 | shield bearer | y | 0.1 | 15 | CP3 | 1:15 |
| 7 | Under the Arches (optional) | jump, climb | 2 | – | y | 0.1 | 15 | | 1:00 |
| 8 | Spillway gatehouse vantage | read the fight | 1 | – | y | 0 | 0 | CP4 | 0:20 |
| 9 | Spillway: enemy controls the water | sluice (twist) | 4 | – | y | 0.4 | 30 | | 2:30 |
| 10 | Tower stair, look back | rest, aspiration | 1 | – | n | 0 | 0 | | 0:50 |
| 11 | Dam Crest, 3 waves | everything (conclude) | 5 | – | y | 0.6 | 20 | CP5 a/b/c | 2:45 |
| 12 | Valve + water-flows payoff | payoff | 1 | – | n | 0 | 0 | | 0:40 |

That's 14:30 on the critical path, or 15:30 with the optional loop. Intensity runs 1 1 3 1 2 3 (2) 1 4 1 5 1: peaks rise and every peak has a rest on both sides.

### Metric bands used for every dimension below

These come from your kit: jump 1.2 m high and 3 m long, whip 10 m, run 6 m/s. The percentages are my working defaults, so tune them.

| Thing | Critical path | Never use (looks possible, isn't reliable) | "Clearly impossible" |
|---|---|---|---|
| Jump gap | ≤ 2.2 m (73% of 3 m) | 2.7–3.9 m | ≥ 4 m |
| Hop-up ledge | ≤ 0.9 m (75% of 1.2 m) | 1.1–1.6 m | ≥ 2 m, or a marked climb |
| Whip target (wheel, enemy) | 6–8 m (60–80% of 10 m) | 9–13 m | ≥ 14 m (good for teasing a wheel you'll reach later) |
| Landing pads | ≥ 2 × 2 m (third-person camera) | | |

Wheels get one affordance colour and shape, used everywhere and nowhere else. Every drop I've specified is ≤ 3 m and assumes that's under your fall-damage threshold (please confirm).

### Space by space

**1. Entrance hall (keep 20×20 m).** Knock the far wall out into an 8 m-wide arched loggia. Through it, show the aqueduct span crossing the valley and, at its end, a greybox valve tower on a dam, about 40 m tall and 150–250 m away. That is the level's global landmark. Cut the cutscene to ≤ 30 s and end it with the NPC pointing at the tower. Water should already be visible running in the channels below.

**2. Corridor A → Flooded channel (60 m → 35 m).**
- A 3.5 m walkway runs alongside a full channel (4 m wide, 2 m deep), with open arches to the valley every 6 m.
- At 25 m the walkway ends at a wall. The route continues through a 3 × 2.5 m culvert in the channel floor, which is only passable once the channel is drained.
- The sluice wheel sits on a pier across the channel, 7 m from the walkway end. Whip it: the water roars out through the arches toward the valley in about 3 s. That gives you sound, motion and a leading line in one beat.
- Steps lead down into the channel. Put 3 arrows on the channel floor, visible through the water before it drains.
- No enemies. This beat teaches that "the whip works sluices at range, and water level decides the route."

**3. Room 1 → Sluice Yard (keep 25×25 m footprint; 3 floor planes).**
- *Entry:* a balcony at +3 m (F1) overlooking the yard. Enemies start unaware, so this is the read-and-plan vantage. Down is by ladder or a 3 m drop.
- *Floor:* a drained channel (4 m wide, 2 m deep, F-1) cuts the yard diagonally. Cross it by a stone bridge or a plank, or through it using steps at both ends plus two marked climb ledges. Grunts need nav links on the steps.
- *Height:* a scaffold tower at +3 m in the far corner with 1 archer, reachable by marked climbs.
- *Water:* a sluice wheel at the channel head, 7 m from the balcony. Whipping it floods the channel in 3 s; anyone on the channel floor is washed out (knockdown plus heavy damage). It refills or drains on a 20 s cycle, so it's a reusable tool and not a one-off trick.
- *Enemies:* 3 grunts (2 patrolling through the channel on a ~20 s loop) and 1 archer, down from 4 grunts.
- *Approaches:*
  - (a) Drop in and brawl.
  - (b) Time the flood on the patrol.
  - (c) Shoot the archer from the balcony at about 18 m, or whip him off the scaffold from the ground (horizontal 6 m, ≈ 6.7 m pull).

**4. Corridor B → Arch walk (50 m → 30 m).** A rest beat with open arches, the span and tower ahead, and 4 arrows on a 0.9 m ledge.

**5. Lever room → Twin Sluices (think, no combat; about 25×20 m).**
- *Layout, near to far:* near bank → channel B (drained, 4 m wide, 2 m deep, steps both sides) → central pier (4 m) → channel A (full) → far wall. The exit culvert is in channel A's floor.
- *The wheels:* both are on the near bank, 7 m from the pier. W1 drains A into B; W2 drains B into A. Show the link with visible pipes and the water moving between channels.
- *Intended solution:* cross B to the pier first, whip W1 from the pier. B floods behind you, A drains, and you drop into A and leave.
- *Likely first try:* whip W1 from the near bank. A drains but B fills, cutting off the pier. W2 resets it.
- *Insight:* "the water has to go somewhere; be on the right side before you move it." It's a cheap, non-lethal fail.
- *Rule:* a channel the player is standing in floods over 5 s, never instantly, and has steps out.
- *Hand-traced, not machine-verified:* there are two water states and four positions. The intended solution is 3 actions. The wrong-order state is always recoverable with W2 from the near bank, so there's no softlock.

**6. Corridor C → The Span (70 m → 40 m; exterior, on top of the aqueduct, F2).**
- A 6 m-wide channel-top walkway with 1 m parapets. The valve tower sits dead ahead for the full 40 m, which fixes "where am I going?"
- *Shield bearer, alone:* visible from 25 m as he advances. Counters: the whip-pull breaks his guard (staggers him, ~2 s; confirm this is feasible), a dodge-roll behind him, or arrows to his back.
- *Gate:* delete the 8 s gate. The far gate is a sluice gate whose wheel you whip (instant feedback).
- *Optional route:* at the midpoint, a ladder goes down under the arches (beat 7).

**7. Side branch → Under the Arches (optional loop).**
- From the Span's midpoint, a 6 m ladder down leads to scaffolding along the arch piers: one 2.2 m jump, one marked climb, 5 arrows, and a vista down the valley.
- It ends at a ladder up into the Spillway's upper terrace by a side door. That gives the explorer high ground and an unseen flank to start the next fight from. No walk back.
- It reads as optional: narrower (2 m scaffolding), off-axis, and seen from the Span through gaps in the parapet.

**8. Gatehouse (new, small).** Checkpoint, 4 arrows, and a grated window over the Spillway showing the enemy layout and the sluice-keeper at the wheel. Players read and plan here, and the beat doubles as the rest before the peak.

**9. Room 2 → Spillway: the twist (25 × 30 m, two tiers).**
- *Basin (F0):* 25 × 18 m, with six stone pillars, tops at +0.9 m, 2.5 × 2.5 m, 2.2 m gaps between them.
- *Terrace (F1, +3.5 m):* along two sides, holding the sluice wheel and 2 archers.
- *Connections between tiers:* a stone stair, two marked climbs and a scaffold ladder.
- *Twist:* the enemy uses the water on you. One archer is the sluice-keeper. While he's alive, he pulls the wheel every ~25 s. A 3 s telegraph (horn, spray at the gate) is followed by a 4 s surge across the basin floor: knockdown and ~15% HP for anyone on it, grunts included. Players dance between pillars and terrace until they kill or whip-pull the keeper (he stands ~7 m from the pillar nearest the terrace). After that, the wheel is theirs and the surge goes onto the remaining grunts.
- *Enemies:* 3 grunts and 1 shield bearer in the basin, 2 archers on the terrace (one is the keeper). Ranged enemies hold position.
- *Approaches:* go for the keeper first (stairs or climb), use the flank door from beat 7, or brawl on the pillars and time the surges.

```
Section through the Spillway (looking north, not to scale)
F1 +3.5  terrace: archers, wheel                          terrace
______________                                     ______________
              |climb            pillars +0.9      |
              |     ▄▄    ▄▄    ▄▄    ▄▄          |
F0  basin     |_____||____||____||____||__________| 
              ~~~~~ surge 0.6 m, 4 s ~~~~~~~~~~~~~
```

**10. Corridor D → Tower stair (keep ~60 m of path, but make it vertical).** An external scaffold switchback climbing 12 m up the tower base. Include two short marked climbs, the valve house above, and a look back over the whole route (span, yard, channel). This is the rest before the climax and the payoff for the landmark.

**11. Room 3 → Dam Crest: conclusion (reshape from 25×25 to 40 × 14 m along the dam top).**
- *Layout:* two channels (3 m wide) cross the crest at 13 m and 27 m, each with its own wheel on the reservoir-side parapet. Channel 1 has a bridge. Channel 2's bridge is broken, so enemies coming from the far side must use the channel floor.
- *Height:* scaffold archer towers at +4 m (3 × 3 m tops) on the two far corners, with marked climbs.
- *Edges:* the reservoir side and the valley side are both railed boundaries.
- *Waves (same 6 grunts as now, at most 3 melee chasers at once):*
  - W1: 2 grunts + archer on tower A.
  - W2: 2 grunts + shield bearer crossing channel 2's floor. Flooding it now is the satisfying moment.
  - W3: 2 grunts + archer on tower B.
- *Checkpoint:* at the start of each wave, so a death replays ≤ 20 s.
- *Target:* a narrow win, not the current swarm.

**12. Valve room (keep).** Put the valve across an 8 m gap so it's a real whip pull. In the cutscene, the camera pulls back from the valve house and follows the water down the dam, along the span and into the channels the player drained. The player's route fills with water, which finally makes it an aqueduct.

---

## Two-week plan (10 working days), highest impact per hour first

| Days | Work | Why first |
|---|---|---|
| 1 | Open the walls (entrance loggia, arches on A/B, Span exterior); greybox the valve tower and dam silhouette; shorten corridors; delete the 8 s gate | Cheapest fix for "where am I going?" and "corridor" |
| 2–3 | Dam Crest (waves, channels, towers) | Where your deaths and likely overrun are |
| 3–4 | Sluice Yard and Spillway geometry + flood/surge scripts | Kills "same room three times" |
| 5 | Internal test with 2–3 people who haven't seen it; fix | Catch nav and scripting breaks early |
| 6–7 | Flooded channel teach, Twin Sluices, Span shield bearer | Teaching chain |
| 8 | Under the Arches loop; valve payoff camera | Polish of the arc |
| 9 | Playtest with 5–8 fresh players against the cards below | |
| 10 | Fix what failed; write the precious list for art | Before art lock |

**If you fall behind, cut in this order:**
1. Under the Arches: delete the side branch outright rather than keep a dead end.
2. The sluice-keeper AI: replace it with a surge on a fixed 25 s timer.
3. Twin Sluices: fall back to a single wheel across a drained channel at 7 m.
4. The payoff camera.

Never cut the landmark, the three distinct arenas or the Dam Crest waves.

**Precious list for art lock:**
- Channel widths and depths.
- Pillar heights and gaps.
- Wheel distances (6–8 m) and the single wheel colour/shape.
- Every arch sightline to the tower.
- Climb-ledge marking.
- Scaffold top sizes.

Art may change everything else.

## Keep

- The verb set and the target length.
- The entrance → valve-room spine.
- The whip as the level's tool.
- Ending on a big water payoff.

Your measured 0.6 deaths average is a good baseline. The aim is to move the difficulty into a fight people remember, not to raise it.

## What the next playtest should check (set the thresholds before testing)

| ID | We believe | Metric | Pass | If it fails |
|---|---|---|---|---|
| H1 | Players always know where to go | Testers asking "where am I going?" or backtracking > 10 s | ≤ 1 of 8 (was 3/8) | Light the tower top; add birds/smoke at it; frame it through a single arch |
| H2 | The whip becomes a combat tool | Testers who whip an enemy or a wheel during a fight | ≥ 6 of 8 (was 1/8) | Move wheels nearer the fight's natural path; make the keeper more visible |
| H3 | The bow has a job | Testers who fire ≥ 3 arrows | ≥ 5 of 8 (was 2/8) | Put archers higher, further from the melee path |
| H4 | Fights are distinct | "Describe the level": testers who name ≥ 2 arenas by a distinct feature | ≥ 6 of 8 | Push the arena shapes further apart |
| H5 | Twin Sluices teaches by failing | Solved in ≤ 2 min with no help | ≥ 6 of 8 | Make the pipe link more visible; move W2 next to W1 |
| H6 | The Dam Crest is a narrow win | Median deaths there, and median total time | ≤ 1 death; 14–16 min | Remove one W3 grunt; add a health pickup on the loop |

Log `enter_/exit_/death_` events per beat id (b01–b12) so per-room times and a death map come out automatically.

## Assumptions I need you to confirm

1. What happens to the player in deep water (swim, slow wade, or respawn)? I've designed everything so the player never has to enter deep water.
2. Your fall-damage height. I've kept every drop at ≤ 3 m.
3. Can the whip-pull stagger a shield bearer and pull an archer off a 3–4 m perch? If not, the counters become roll-behind and arrows.
4. Can grunts climb marked ledges? I've assumed they can't, which is why archers, not grunts, contest the high ground.
5. Where are your current checkpoints, and what are the per-room times behind the 17 minutes?

---

<details><summary>Appendix: checks run</summary>

- **Current level beat chart** (my duration estimates; checkpoint at room doors assumed), `beat_lint.py`: **FAIL**.
  - 537 s with no choice from the entrance to Room 2, and 340 s from Corridor D to the end.
  - Room 3 expected setback 20 s (budget 10 s), and Room 3 carries both the peak intensity and the peak replay cost.
  - Corridors B, lever room and C form 3 flat beats in a row.
  - Zero new concepts in the whole level.
- **Proposed beat chart**, `beat_lint.py`: **PASS** on all 8 checks (rest around peaks, peak runs, new concepts ≤ 1 per beat, choice gaps ≤ 120 s, replay budget, peak vs replay, checkpoints, flat stretches).
- **Proposed topology**, `graph_check.py`: goal reachable, 12/12 spaces reachable, no softlocks, no dead ends, 1 loop (Span → Under the Arches → Spillway).
- **Twin Sluices**: hand-traced, not machine-verified.
- **Not modelled by any script:** combat difficulty, AI navigation, surge and flood timing, camera. These are playtest risks (H2–H6).

</details>
