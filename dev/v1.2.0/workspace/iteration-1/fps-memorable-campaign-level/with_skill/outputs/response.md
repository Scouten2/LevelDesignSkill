# HALYARD: a level where gravity is altitude

**The idea.** The shipyard is a spinning ring station, so gravity depends on how far you are from the centre. On the rim you weigh what you always weigh. One deck up the spoke you weigh half that, and one more deck up you weigh a quarter. At the hub there is no gravity at all. The enemies wear mag boots and move the same at every height. You don't have mag boots, so the higher you climb, the more of the air belongs to you. The level climbs one spoke, crosses the weightless drydock where the warship is being built, and comes back down a second spoke.

**Signature moment** (what players will tell their friends): *"At the centre of the station I cut the clamps on the warship's engine core, and it fell down the other spoke, smashing through every deck. Then I jumped in after it, and I got heavier the whole way down."*

A second moment backs it up: *"In the drydock there was no down. The grunts were standing on the walls and the ceiling all around me."*

**Promise.** The first view, from the arrival gallery, shows three things: spoke A rising 200 m to the hub, the engine core being winched up the far spoke B, and the extraction bay on Ring B, 150 m away across open vacuum. The exit is close, but the only route to it is up, across and down. Players see the core early, so the drop is a payoff and not a random event.

**Why this idea.** It changes every verb you listed without adding a new system. Jump height and jump distance double on each deck. The grapple's job changes with height: on the rim it is the only way across a gap, higher up it is for steering and braking, and in the hub it is how you move. Heavies' shields can be jumped over in low gravity. Drones own the air at full gravity and are on equal terms with you at a quarter. It also fits a real ring station: at 200 m radius and 2.1 rpm, 1 g on the rim is physically correct.

Nearest existing ideas: zero-g sections (Dead Space, Prey) and ring-station vistas. What's different here is that gravity changes gradually along the whole level instead of being one set piece, and the gradient is run in reverse on the way down.

Two concepts lost the vote:
- "Crane orrery": you hijack gantry cranes so their hull plates become your bridges and cover. It was too close to Clockwork Mansion and needed heavy moving-part tech.
- "Tomorrow's floor": a blueprint hologram shows geometry the yard will build 60 s from now. Its timing was hard to read, and it needed three versions of a large space.

---

## 1. The rules (keep these for the whole level)

**Invariants**
1. **Gravity depends only on altitude, and it steps at painted band lines.** It never changes over time and never changes mid-room without a line.
2. **Each band up, you jump twice as high and twice as far, and you can drop twice as far safely.** Everything airborne scales by 1/g.
3. **Enemies wear mag boots.** Grunts and heavies walk the same in every band and never jump. Drones ignore gravity.

**Band table.** These values follow from your kit: 120 cm per jump, so a double-jump apex of about 2.4 m and about 5 m of running distance at 1 g. Safe drops assume about 6 m at 1 g (please confirm, see §9). Altitude is measured above the rim floor.

| Band | Altitude | Spaces | Double-jump apex | Double-jump distance | Safe drop (90% of threshold) | 3.6 m gauge wall | 7.5 m gauge gap |
|---|---|---|---|---|---|---|---|
| 1.0 g | 0–25 m | Rim A Foundry, Ladderwell base, Rim B Impact Hall | 2.4 m | 5 m | ≤ 5.4 m | 150%, clearly impossible | 150%, impossible |
| 0.5 g | 25–125 m | Ladderwell top, Half Decks A/B (+100 m) | 4.8 m | 10 m | ≤ 10.8 m | 75%, routine | 75%, routine |
| 0.25 g | 125–175 m | Truss Garden, Quarter Decks (+150 m) | 9.6 m | 20 m | ≤ 21.6 m | 38% | 38% |
| 0 g | 175 m + (hub axis +200 m) | Collars, Drydock, Cradle | drift | push-off | n/a | n/a | n/a |

**Gauge modules.** The yard uses two standard sizes everywhere: a **3.6 m plate rack** and a **7.5 m bay gap**. Both are impossible at 1 g and routine at 0.5 g, so players can read their own weight from objects they have already learned. Build the blockout grid on 7.5 m bays.

**Forbidden "looks makeable" zones (100–130% of the move).** Keep these out of each band:
- 1 g: ledges 2.4–3.1 m, gaps 5–6.5 m.
- 0.5 g: ledges 4.8–6.2 m, gaps 10–13 m.
- 0.25 g: ledges 9.6–12.5 m, gaps 20–26 m.

**Grapple.** Critical anchors go no more than 22 m from where the player takes off. Nothing that looks like an anchor should sit 25–29 m away.

---

## 2. Structure

The layout is two parallel towers, 150 m apart, joined at the top by a horizontal drydock. Ring A (the foundry) and Ring B (the launch ring) share one axis. Their spokes point the same way, so in Unreal both towers have world -Z as "down". **No gravity flip or level seam is needed.**

```mermaid
flowchart TD
    A0["Arrival gallery<br/>vista · 1 · F0 · 1g"] ==> A1["Foundry floor<br/>combat · 3 · F0 · 1g"]
    A1 -->|"grapple over slag channel"| A1b["Casting gantry<br/>flank · 3 · F0"]
    A1b --> A2
    A1 ==> A2["Ladderwell<br/>climb, first band line · 2 · F0–F1"]
    A2 ==>|"⇅lift (rest)"| A3["Half Deck A: Plate Shop<br/>combat · 4 · F2 · 0.5g"]
    A3 --> A3m["Mezzanines / crane rail<br/>high route · 4 · F2"]
    A3m --> A3r
    A3 ==> A3r["Shift-change room<br/>rest · 1 · F2"]
    A3r ==> A4["Truss Garden<br/>air combat · 4 · F2–F3 · 0.25g"]
    A4 --> A4s["Outrigger cache<br/>secret · 2 · F3"]
    A4s --> A5
    A4 ==> A5["Collar A<br/>compression · 2 · F3–F4"]
    A5 ==> H1["Drydock 0g<br/>signature fight · 5 · F4"]
    H1 --> H1i["Inside the hull frames<br/>CQB route · 4 · F4"]
    H1i --> H2
    H1 ==> H2["Cradle<br/>clamp fight · 5 · F4"]
    H2 -.->|"↓push off into spoke B (one-way)"| B1["Quarter Deck B hole<br/>the Fall · 4 · F3 · 0.25g"]
    B1 -.->|"↓drops 12m, 13m (one-way)"| B2["Line gantry 125<br/>breath · 2 · F3"]
    B2 -.->|"↓drops 10, 9, 6 m (one-way)"| B3["Half Deck B wreck<br/>skirmish · 3 · F2 · 0.5g"]
    B3 -.->|"↓counterweight cage (one-way)"| B4["Cage ride / survey<br/>rest · 1 · F1"]
    B4 ==> B5["Impact Hall<br/>two-band finale · 5 · F0–F1"]
    A0 -. vista .- H2
    A0 -. vista .- B5
    A3r -. vista .- A0
    H2 -. vista .- B5
    classDef crit stroke-width:3px
    class A0,A1,A2,A3,A3r,A4,A5,H1,H2,B1,B2,B3,B4,B5 crit
```

Floors: F0 is the rim, F1 +25–40 m, F2 +100 m (Half Decks), F3 +150 m (Quarter Decks), F4 the hub (+200 m). The descent is deliberately one-way, because this is a campaign level that commits forward.

**Section, looking along the station axis** (not to scale horizontally):

```
alt   SPOKE A (climb)                     HUB                       SPOKE B (descent)
+200  ....Collar A====[ DRYDOCK 0 g: 60 m dia x 150 m, warship spine on axis ]====Cradle/Collar B....
+175  ---- 0 g line ----------------------------------------------------------- 0 g line ----
+150  Quarter Deck A (truss, nets @138)                                 Quarter Deck B (hole) CP8
+125  ---- 0.25 / 0.5 line (Truss Garden lower lanes, net @112) ---- Line gantry 125 ---------
+100  Half Deck A: Plate Shop, Shift room CP4                         Half Deck B wreck CP9
       |  freight lift +40 -> +100                                    |  counterweight cage +100 -> +30
+40    Lift platform                                                  Cage stop / survey
+25   ---- 1.0 / 0.5 line (Line landing) --------------------------- band ring around crater --
0     RIM A: Arrival gallery, Foundry  <-- 150 m vacuum gap -->        RIM B: Impact Hall, extraction
```

---

## 3. Beat chart (target 17–20 min first time; about 19.5 min as charted, including expected deaths)

| # | Beat | Mechanic (stage) | Int. | Emotion | New | Choice | Exp. deaths | Replay cost (s) | CP | Dur. | Guidance cues |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Arrival gallery, ring vista | look (promise) | 1 | awe | – | n | 0 | 0 | CP1 | 0:30 | spoke A dead ahead; core visibly climbing spoke B |
| 2 | Foundry floor | 1 g combat; grapple crosses the 7.5 m gauge gap | 3 | power | – | y | 0.5 | 20 | | 2:00 | anchors in affordance colour; casting-gantry flank |
| 3 | Ladderwell | gravity bands (introduce) | 2 | surprise | gravity bands | y | 0.2 | 10 | CP2 | 1:15 | painted line + hum pitch shift; 3 m ledge just above the line |
| 4 | Freight lift | rest, look back | 1 | anticipation | – | n | 0 | 0 | | 0:30 | gallery shrinks below; hub grows |
| 5 | Plate Shop | 0.5 g combat (develop: over the shield) | 4 | mastery | – | y | 1 | 15 | CP3 | 2:15 | mezzanines readable from the lift door; heavies face the door |
| 6 | Shift-change room | rest, look back | 1 | relief | – | y | 0 | 0 | CP4 | 0:30 | window to Rim A, 100 m below |
| 7 | Truss Garden | 0.25 g air combat vs drones (develop 2) | 4 | exhilaration | – | y | 1 | 15 | | 2:00 | collar light above; nets below; three truss lanes |
| 8 | Collar A | compression; the last jump never comes down | 2 | held breath | zero-g push-off | n | 0 | 0 | CP5 | 0:40 | tunnel converges on light; sound drops out |
| 9 | Drydock | 0 g fight, enemies on every wall (twist) | 5 | awe-fear | – | y | 1.5 | 15 | CP6 | 2:15 | cradle glow at the only lit end; warship spine as a rail |
| 10 | Cradle clamps | 0 g fight vs anchored heavies | 4 | resolve | – | y | 1 | 20 | CP7 | 1:15 | two clamp lights; alarm horn |
| 11 | Watch it fall | release (signature) | 1 | stunned | – | n | 0 | 0 | | 0:30 | core shrinks below; impacts get louder |
| 12 | The Fall | descent, gravity grows (twist 2) | 4 | vertigo | – | y | 1 | 10 | CP8 | 1:15 | the core's smash path is the route; band lines lit |
| 13 | Half Deck B wreck | 0.5 g skirmish on a burning deck | 3 | urgency | – | y | 0.5 | 15 | CP9 | 1:00 | fire lights the hole; cage motor sound |
| 14 | Counterweight cage | rest; survey of the finale | 1 | dread-calm | – | n | 0 | 0 | | 0:30 | crater glowing below; extraction bay doors |
| 15 | Impact Hall | two-band finale (conclude) | 5 | triumph | – | y | 1.5 | 12 | CP10 | 2:30 | band ring around the crater; dropship lights |
| 16 | Extraction | exit; look up the spoke | 1 | release | – | n | 0 | 0 | | 0:30 | spoke B hole frames the hub |

**How the idea develops through the level.** Each use adds a new variable:
1. **Introduce (Ladderwell, 1 → 0.5 g).** You jump higher above a line.
2. **Develop (Plate Shop, 0.5 g).** Jumping becomes a combat tool: hop over a heavy's shield.
3. **Develop 2 (Truss Garden, 0.25 g).** You can now meet drones in the air, and overshooting becomes a new risk.
4. **Twist (Drydock, 0 g).** There is no down. Push-off and grapple are your only movement, and enemies stand on every surface. The setup is invariant 3 (mag boots), which the player has watched for 8 minutes.
5. **Twist 2 (The Fall, 0.25 → 0.5 g).** The gradient runs in reverse. The player gets weaker as they go, and their safe drop halves at every line.
6. **Conclude (Impact Hall).** One arena holds both bands at once, and the player chooses heavy or light from moment to moment.
7. **Retire.** The level ends at 1 g, looking up the hole you made.

---

## 4. Spaces (blockout spec)

**Assumed player capsule:** 68 cm wide, 176 cm tall (UE default 34/88; replace with your character's values). **Grid:** 7.5 m bays, 0.5 m sub-grid.

### A0 Arrival gallery (Rim A, 1 g), 0:30
- **Space:** a glazed observation gallery, 20 × 8 m, ceiling 6 m.
- **The view:**
  - Spoke A rises dead ahead and is framed by the gallery's centre mullion.
  - The axial skylight shows the drydock with the warship.
  - Through the side glazing, Ring B is 150 m away. Its spoke has the glowing core moving upward on a freight cradle, and its extraction bay is lit at the base.
- **Two cues:** the core is the only moving bright object, and a VO line names it.
- **Rim floor:** build it flat in the blockout. Fake the 200 m ring curvature with a distant background mesh.

### A1 Foundry floor (1 g), 2:00
- **Space:** a 52 × 30 m hall, 18 m ceiling. Casting pits split it.
- **Slag channel:** 7.5 m wide. That is the gauge gap, at 150% of your 1 g jump, so it reads as uncrossable. It is lethal.
- **Approaches:**
  - **Direct:** two grapple anchors over the channel, 12 m and 18 m from the take-off lips.
  - **Flank:** the casting gantry at +6 m, reached by stairs, gives a 30 m rifle lane down onto the floor.
  - **Close:** shotgun pockets under the gantry.
- **Enemies:** 6 grunts and 1 heavy whose shield faces the channel. Here the heavy has to be flanked sideways, with a slide under the 1.0 m-high ladle rails.
- **Feeds the twist:** the player sees that the 3.6 m plate racks and the 7.5 m channel are out of reach at 1 g.

### A2 Ladderwell (band line at +25 m), 1:15. Combat-free teaching.
- **Space:** a 30 × 30 m square shaft inside spoke A.
  - **L0** floor (0 m) → stairs → **L1** mezzanine (+12 m) → grapple (14 m, 60% of range) → **L2** Line landing (+25.2 m). The line is painted across the landing, and the station hum drops a fifth in pitch above it.
  - **L2 → L2b:** a 3.0 m jump-up. At 0.5 g that is 62% of the move; at 1 g it would be 125%. Keep every ledge below the line out of the 2.4–3.1 m zone, so that this is the first 3 m ledge the player can climb.
  - **L2b → L3:** the 7.5 m gauge gap (75%). A safety net sits 7 m below it with a ladder back to L2.
  - **L3 → L4:** grapple to the lift platform at +40 m.
- **Rule:** grapple anchors exist only at the L2 lip and under L4. Without that rule the grapple skips the whole lesson (see verification).
- **Watch-for detail:** hanging chains below the line swing at the normal rate. Above the line they swing at 0.7× (pendulum period scales with 1/√g).

### A3 Plate Shop (Half Deck A, +100 m, 0.5 g), 2:15
- **Space:** 45 × 30 m, ceiling 14 m (4.8 m apex + 6 m mezzanine + margin). Mezzanines at +6 m run along both long sides, reached by 3.6 m racks followed by a 2.4 m step.
- **Enemies:**
  - 2 heavies with 2.2 m shields, facing the lift door. A single jump at 0.5 g peaks at 2.4 m, so the player can hang over a shield for about 1.4 s and shotgun down.
  - 8 grunts, 2 drones.
- **Approaches:**
  - over the shields;
  - the mezzanine high route with rifle;
  - the overhead plate-crane rail, using grapple anchors every 15 m.
- **Mid-encounter checkpoint:** after wave 1.

### A3r Shift-change room (+100 m), 0:30
- **Purpose:** rest, ammo, and CP4.
- **Look back:** a floor-level window shows the Foundry 100 m below.
- **Optional:** a lore locker.

### A4 Truss Garden (+100 → +150 m, band line at +125), 2:00
- **Layout:** three vertical lanes ("window panes"):
  - **Left:** a truss lattice with nets at +112 m and +138 m. A miss costs 10–15 s of climbing back.
  - **Centre:** a chain of crane booms 12–18 m apart. At 0.25 g that is 60–90%, so this lane is the fast route.
  - **Right:** the exterior outrigger, which holds the secret cache (see below).
- **Enemies:** 6 drones in two waves, plus 2 rifle grunts on fixed catwalks at +150 m. This is the first place you can fight a drone at its own height.
- **Ceiling rule:** where jumping is meant to happen, keep 11 m or more of headroom (9.6 m apex). Where you lower it, make the low ceiling obvious.
- **Secret: Outrigger cache** (e.g. a shotgun mod).
  - It is a 15 m leap from the right lane, with a net underneath.
  - It is visible from the centre lane, and a drone parks beside it as an invitation.
  - It loops back into Quarter Deck A.

### A5 Collar A (+175 m line), 0:40
- **Space:** an 8 m diameter, 15 m long tube with rotating ribs (visual only).
- **The moment:** the player's last jump from Quarter Deck A carries them through the 0 g line, and they never come down. Sound thins out, and the collar opens onto the drydock (compression, then reveal).

### H1 Drydock (0 g, axis +200 m), 2:15
- **Space:** a 60 m diameter cylinder, 150 m long. The unfinished warship's spine (24 m diameter, open frames) runs down the axis. Only the far end (the cradle) is lit warm. Everything else is cool, so the player always knows which way is forward.
- **Zero-g rules:**
  - Jump becomes a push-off along your aim, two pushes per surface touch.
  - Touching any surface clings (stops you and refreshes your pushes).
  - The grapple pulls as normal, which now makes it your fastest move.
  - The camera stays world-upright, with no roll.
- **Enemies:** about 10 mag-boot grunts on walls, ceiling and hull, spread 120° apart so threats come from every direction. 2 heavies anchored on the hull. Drones arrive 4 + 4.
- **Three routes to the cradle:**
  - **Along the spine:** frame cover, but heavies.
  - **Wall scaffolds:** fast, exposed to grunts.
  - **Inside the hull frames:** dark, close quarters, shotgun.
- **Checkpoint:** mid-route checkpoint at the spine's midpoint.

### H2 Cradle (Collar B mouth), 1:15
- **Space:** the 24 × 8 m engine core sits on its cradle. Two clamp consoles are 20 m apart on opposite sides, and each is guarded by an anchored heavy.
- **Resolve:** when both clamps are released, the cradle's motor reverses and shoves the core out through the 0 g line.

### B0 Watch it fall, 0:30
- **What happens:** the core accelerates away "downward". Ignoring breakage losses, it hits Quarter Deck B about 4.5 s after release (hand-computed), Half Deck B about 3 s later, and the rim about 3.5 s after that. Each impact is louder and closer together. Dust and light come back up the hole.
- **Cue to follow:** the cradle lip is the only exit, and a rising updraft of sparks points into the hole.

### B1–B2 The Fall (0.25 → 0.5 g), 1:15
The route is the wreckage the core left behind.
- **Safe chain** (checked by script, no move needed beyond stepping off):

| From → to | Altitude | Drop | Band | Fall class |
|---|---|---|---|---|
| Collar lip → Quarter Deck B hole rim (CP8) | 170 → 150 m | 20 m | 0.25 g | committed |
| optional plate shelf | 170 → 160 → 150 m | 10 m + 10 m | 0.25 g | committed |
| Quarter Deck B → torn truss gantry | 150 → 138 m | 12 m | 0.25 g | committed |
| gantry → Line gantry 125 | 138 → 125 m | 13 m | 0.25 g | committed |
| Line gantry → burning crane boom | 125 → 115 m | 10 m | 0.5 g | committed |
| boom → cradle counter-rail | 115 → 106 m | 9 m | 0.5 g | committed |
| counter-rail → girder stub | 106 m | 6 m jump (60%) | 0.5 g | or grapple (25%) to Half Deck B |
| girder stub → Half Deck B (CP9) | 106 → 100 m | 6 m | 0.5 g | committed |

- **Expert route:** freefall straight down the core's hole from Quarter Deck B to Half Deck B, 50 m. That crosses a band line and is lethal without braking (hand-computed: about 18.75 m at 1 g equivalent).
  - In UE the default `DoJump` sets `Velocity.Z = max(Velocity.Z, JumpZVelocity)`, so a timed air jump cancels a fall. The grapple (4 s cooldown) is the second brake.
  - Signpost the hole as the fast option, and keep CP8 at its lip so a miss costs about 0 s.
- **Enemies:** drones chase you down the shaft. Fight them with the shotgun at close range.

### B3–B4 Half Deck B wreck (0.5 g, 1:00) → counterweight cage (0:30)
- **Wreck:** 6 dazed grunts and 1 heavy on a burning deck with a 10 m hole through it.
- **Cage:** the counterweight cage rides from +100 m to +30 m (70 m at 3.5 m/s ≈ 20 s). It is the survey vantage over the finale: the player reads the crater, the tiers and the band ring before committing.

### B5 Impact Hall (Rim B), 2:30, finale
- **Space:** a 60 × 40 m launch hall with the core embedded in a crater at the centre (giant cover and landmark). Above the crater, a 30 m diameter well rises into the base of spoke B.
- **Two bands in one arena:**
  - Floor and tiers at +5, +10, +15 and +20 m around the walls are **1 g**. Tiers are 5 m apart, which is below the 5.4 m safe drop. They connect by stairs, with grapple anchors 15–20 m apart.
  - The **band ring at +25 m** (a 30 m gantry ring around the well) and catwalks at +28 and +36 m are **0.5 g**.
- **Waves:**
  - **W1:** grunts and 2 heavies on the floor. At 1 g you can no longer hop shields, so you slide-flank or grapple up into the light band.
  - **W2:** drones from the launch-rail tunnel. Phase checkpoint after W2.
  - **W3:** 3 heavies and grunts arrive by tram while the dropship lands on the launch rail.
- **The decision every few seconds:** go up where you're light, or down where the exit is.

### B6 Extraction
The last frame looks up the hole the player made, all the way to the hub.

---

## 5. Making it in Unreal (blockout notes)

- **Bands.** Use trigger volumes at the band lines that multiply the character's `GravityScale` by 1.0, 0.5, 0.25 or 0, keeping your project's base scale. Apply the same band to physics props, grenades and debris (`ProjectileMovement` gravity scale) so tossed objects show the player their weight.
- **Fall damage.** If it's based on impact speed it scales with the band automatically. If it's based on height, convert it per band.
- **Zero-g.** Inside the hub volume:
  - Stay in `MOVE_Falling` with `GravityScale` 0.
  - Override Jump to `LaunchCharacter(camera forward × ~900 cm/s)`, two per surface touch.
  - On hit, zero velocity and refresh the pushes (cling).
  - Set low `AirControl` and cap drift speed.
  - That is a few days of programmer time, and it is the **riskiest piece**: prototype it first.
- **Enemies.**
  - Mag boots mean normal navmesh and no jump nav links on the decks.
  - In the drydock, wall and ceiling grunts are pawns placed at an angle with movement locked. They aim, crouch and peek, but don't path. That keeps the "enemies on every wall" moment cheap.
  - Drones use your existing flying AI.
- **Ring gap.** The vacuum between the two rings is a kill volume. Show something being flung off early (a loose plate at Rim A) so players know it's lethal.
- **Scale.** Two 200 m towers 150 m apart, joined by a 150 m drydock: about 250 × 100 × 220 m in World Partition. Flag the long views down the spoke shafts for an occlusion and streaming review.

---

## 6. Week-1 plan, kill criteria and playtest questions

**Cheapest proofs, riskiest first**
1. **Band gym (1 designer, 2 days).** One 60 m tower with three band volumes, the gauge racks and gaps in each band, nets, drop ladders, and grapple anchors at 15, 20 and 25 m. Then add 4 grunts and 2 drones.
2. **Zero-g gym (1 programmer, 3–5 days, in parallel).** A 60 m cylinder with push-off, cling and grapple, plus 6 locked grunts on the walls.
3. **Days 3–5.** Block out the Ladderwell and the Plate Shop at true metrics, then run 3–5 people through them who have not seen the design.

**Kill criteria**
- **Band readability.** On arrival at the Plate Shop, ask testers whether the 7.5 m gap ahead is jumpable. If fewer than 6 of 8 predict it correctly after two cue iterations, add a diegetic gravity readout on the weapon.
- **Zero-g comfort.** If more than 2 of 8 testers lose orientation for more than 20 s, or report discomfort, fall back to a 0.05 g near-weightless band with normal walking. Keep the enemies-on-walls set dressing.

**Playtest hypotheses** (the beats I like most come first, because that's where I'm most likely to be wrong):
- **H1 (signature).** At least 6 of 8 testers jump into the hole within 20 s of the core falling, without a prompt. Asked "what do you remember?", they mention the core or the fall.
- **H2 (drydock).** At least 6 of 8 bring up enemies on the walls unprompted. Median crossing time is 3 min or less, with 2 or fewer deaths.
- **H3 (Plate Shop).** At least 5 of 8 jump a heavy's shield without being prompted.
- **H4 (finale).** At least 5 of 8 cross the band ring twice or more during the fight.
- **H5 (descent).** Players who struggle die no more than once on the safe chain, and at least 2 of 8 try the hole drop.

**Precious list for the art pass** (art must not change these):
- band-line altitudes 25, 125 and 175 m, and their painted lines;
- the 3.6 m and 7.5 m gauge modules;
- net positions;
- grapple anchor positions and colour;
- the three-element arrival vista;
- the drydock's single warm-lit end;
- the core's hole path through spoke B.

**Accessibility hooks**
- an optional gravity readout on the HUD;
- a fall-assist option that auto-brakes with the air jump;
- zero-g comfort settings: no camera roll, a vignette option, and a toggle for the collar rib rotation;
- welding flashes capped at 3 or fewer per second;
- band-line crossings signalled by sound, sight and rumble together.

**Contrast.** Place this level after something cramped and ground-bound. It is open, vertical and mostly quiet vacuum.

---

## 7. What the paper play-through changed

I walked the level as a first-time player, an explorer, an expert, a player who struggles, and a player who gets lost. These are the problems it found and how I fixed them:
- **The grapple made the jump lesson skippable.** With a 25 m grapple and anchors on every surface, the Ladderwell needed no jumping at all. The checker found 9 skips. The fix: grapple anchors are designated points, and the teaching links have none.
- **A struggler-route drop fell on the damage threshold.** A 25 m freefall at 0.25 g sat within 10% of the 24 m damage height ("maybe survivable"). I moved the gantries so every drop on the safe route is 20 m or less, and made the deliberate 50 m drop clearly lethal unless you brake.
- **Deaths were too expensive.** Four fights cost more than 10 s of replay per expected death. I added mid-encounter checkpoints, so the finale is no longer both the hardest beat and the most expensive one to retry.
- **The level was too long.** The first chart came to 24.8 min. I trimmed it to about 19.5 min.
- **The lost player had no "down" in the drydock.** Fixed with one warm-lit goal end and the warship's spine as a continuous handrail.
- **The finale needed an exact 25 m grapple.** Getting from the floor to the band ring was exactly at grapple range, so I added the 5 m tiers. Every anchor is now 20 m or less from a standing spot.

---

## 8. Verification (plain language)

- **Layout graph:** checked by script. The goal is reachable and all 18 spaces are reachable. There are no softlocks and 4 loops. The four one-way warnings are the intended commitment drops.
- **Beat chart:** checked by script and passes all 8 checks, including rest around peaks, replay budget, checkpoints and choice gaps.
- **Ladderwell:** checked by script and passes. The hardest link is 75%, there are no skips once the no-anchor pairs are listed, and the level can't be finished without the 0.5 g jump. That last result assumes anchor-only grapple.
- **The Fall, both bands:** checked by script and passes. All safe-route drops are committed, not damaging, and the jump/grapple options are at 60% and 25%.
- **Not checked by script:** the Truss Garden, the Drydock and the finale traversal. Their numbers above are hand-derived. Zero-g movement, enemy behaviour, lift timing and feel are not modelled and are covered by the playtest questions.

## 9. Assumptions I made (please confirm)

1. **Double jump:** 2.4 m apex and 5 m distance at 1 g, from your numbers.
2. **Fall damage:** starts at about 6 m and is lethal at about 15 m at 1 g. This is invented; measure yours in the band gym.
3. **Grapple:** attaches only to designated anchor points. If it attaches to any surface, the climbs need rethinking around its 4 s cooldown.
4. **Air jump:** uses UE's default behaviour, so it cancels a fall.
5. **Enemies:** all three types are already introduced earlier in the campaign; this level teaches only gravity bands.
6. **Capsule:** 68 × 176 cm.
