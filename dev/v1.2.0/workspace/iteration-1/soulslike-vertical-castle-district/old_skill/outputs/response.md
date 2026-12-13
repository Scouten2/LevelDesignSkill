# The Tolling Ward: a vertical castle district

**Pitch.** A walled ward built in a spiral around a rock spur. The keep, its great bell and the boss sit on the summit, directly above the entrance bonfire. You climb clockwise around the hill through a gate square, a market, the rooftops, a chapel and the ramparts. At the top the road fails you: the keep bridge is raised. The way in is *down* the cliff face, into the keep's drain, then up through the keep. When the boss falls, a lift takes you 24 m straight down into the square where you started. The keep was above you the whole time.

**The one idea the level teaches:** *the street is rarely the way. There is always a roof above it and a gutter below it.*

| Step | Where | What the player learns |
|---|---|---|
| Teach | Tanner's Lane | The lane ends at a broken bridge. You go forward by dropping 4 m onto a roof you can clearly see. This is safe and on the critical path. |
| Develop | Market, rooftops, Cistern, scaffold | Enemies stand on the roofs. Roofs drop back to the street. An optional grate drops you into the cistern. A hidden ladder climbs above the archers. |
| Twist | Raised keep bridge | The main road dead-ends 18 m up. The route forward goes down the cliff and then up through the keep. |
| Conclude | Boss | When the boss tolls its bell, you can hide behind pillars or drop into the pit the bell smashed. That second option is the drop reflex the level taught you. |

I considered two other directions. One was a descent into a gorge with the boss at the bottom, which gives dread but makes the climb back out a chore. The other was two stacked cities, a bridge-street above an undercroft, which is strong but doubles the art cost. I went with the spiral ascent for three reasons: it keeps the goal overhead for the whole level (aspiration), it lets every hidden drop loop back toward a known place, and it delivers the "you were above the start all along" reveal you get from the Undead Parish lift. I've used FromSoftware's techniques here, not their layouts.

---

## 1. Brief and numeric targets

- **Verbs:** melee combat, roll, sprint-jump, drop, ladder climb, lever/winch, ride lift.
- **Emotions:** awe at the start, then wary tension, curiosity at the edges, dread in the cistern, unease on the cliff, then triumph and the "aha" of the final lift.
- **Duration:** about 21 min of first-attempt play on the critical path. Retries add 6–9 min (about 7 expected deaths in total), which puts a first-timer at roughly **25–30 min**. Optional content (cistern, scaffold, ledges) adds 6–8 min for explorers.
- **Checkpoints:** Lantern 1 at the entrance (as you asked), plus Lantern 2 at mid-level and Lantern 3 just before the boss stair. With one bonfire, a death in the second half would cost 10+ min. If you really want only one, see the note under the shortcuts table.
- **Net vertical:** +24 m from the entrance to the boss, with three deliberate dips: the dye roof, the cistern at −6 m and the buttress descent from +18 to +8 m.
- **Shortcuts:** 5, and every dangerous stretch ends in one.
- **Hidden vertical routes:** 6. Two are on the critical path and are fully cued. Four are optional.

## 2. Metrics (from your character; dimensions follow these)

**Your values:** capsule radius 42 cm, so width **W = 84 cm**. Height **H = 180 cm** (Unreal half-height 90). Falls up to 8 m are survived, 8–15 m do heavy damage, and anything above 15 m kills.

**Assumed (please measure in a gym and tell me if they differ):**
- Reliable sprint jump of **3.2 m** flat gap with a **0.8 m** apex. For example, JumpZVelocity 500 cm/s at GravityScale 1.6 (g = 1568 cm/s²) gives 500²/(2×1568) ≈ 80 cm apex.
- No mantle; climbing is ladders only.
- Roll of about 3 m.
- I read "survive up to 8 m" as no or light damage up to 8 m.

**Fall bands, used game-wide.** Lookalike drops must behave alike. Around each threshold I've kept a ±10% dead zone where nothing is authored:

| Band | Height | Author drops at | Signal |
|---|---|---|---|
| Free | ≤ 0.8 m (you can jump back up) | steps, kerbs | visible floor |
| Committed | 0.8–8 m | **2.5–6.5 m** | lit landing in view, same "lead roof / timber deck" landing materials every time |
| *dead zone* | 7.2–8.8 m | **nothing** | |
| Costly | 8–15 m | **9.5–12.5 m**, optional only | visible landing plus a corpse/blood smear |
| *dead zone* | 13.5–16.5 m | **nothing** | |
| Lethal | > 15 m | **≥ 20 m**, the gorge is 40 m+ | fog, no visible bottom, scree material, a corpse seen falling in the intro vista |

**In Unreal:** implement fall damage from landing speed, using v = √(2gh). At g = 1568 cm/s², 8 m is about **1584 cm/s** and 15 m is about **2169 cm/s**. At default gravity (980 cm/s²) the same heights are 1252 and 1715 cm/s. Recompute these if you change GravityScale.

**Derived dimensions:**

| Element | Size | Derivation |
|---|---|---|
| Door | 1.4 × 2.6 m | 1.7 W; H + 0.8 m for the third-person camera and jumps |
| Combat street / plaza lane | ≥ 4 m wide | ≈ 5 W, room to roll sideways with camera arms |
| Non-combat passage, keep stair | ≥ 2.5 m wide, ≥ 3.5 m ceiling | 3 W; camera boom clearance |
| Interior fight rooms | ≥ 5 m ceiling | camera over the capsule plus a big enemy's overhead swings |
| Rampart wall-walk | 3.5 m | ≈ 4 W, enough for a 1v1 with camera |
| Stairs | 15 cm rise × 30 cm tread | standard; check against MaxStepHeight |
| Ladders | 0.9 m wide | W + margin |
| Parapets / balustrades | 1.3 m | above the 0.8 m apex: can't be hopped, reads as a wall |
| Ledge dead zone | no ledge 0.75–0.92 m tall | −7% / +15% around the 0.8 m apex, so no ledge looks "maybe jumpable" |
| Gap bands | routine ≤ 2.4 m (75%); nothing 3.2–4.2 m (100–130%); teasers ≥ 4.2 m | % of the 3.2 m jump |

## 3. Layout

### Plan (north up, not to scale; the route spirals clockwise)

```
                                  N
   +----------------------------------------------------------------+
   |  RT rooftops +10.5 ---- L2 chapel terrace +12 ---- BF belfry +18|
   |     |   ^ hidden scaffold      | cloister +12          ||       |
   |     |                          | (ledges above)        ||       |
   |  MK market terrace +6                                  || ramparts +18
   |     |-- MG gatehouse winch (S1)                        ||  (east cliff;
   |     |-- GA grate alley  -> Cistern -6 (under GS)       ||   gorge 40 m+,
   |     |                                                  ||   fog)
   |  TL Tanner's Lane bridge +10       KEEP / Bell Court  RB raised bridge
   |     |   (survey over the market)        +24           |  BU buttress +13.5
   |     |                                  | lift S5      |  DM drain +8 (L3)
   |  GS gate square 0 ========= portcullis (S1)          gorge
   |  L1 Lantern 1, 0 m   <- entry from the south road
   +----------------------------------------------------------------+
```

### Section (the critical path unrolled, heights above Lantern 1)

```
 +24 |                                              [Bell Court boss]==lift S5 (24 m)==+
 +18 |                         [Belfry]==ramparts==[RB]        ^ keep stair            |
 +14 |                     ridge      (bridge raised) ↓4.5 [Buttress roof +13.5]       |
 +12 |              [L2 chapel] ⇅hoist S3                 ↓5.5                         |
 +10 | [lane bridge]  [roofs +10.5]                    [Drain +8, L3]--keep stair-+    |
  +6 |   ↓4 [dye roof]=[market +6]  ↑4.5 scaffold                                    |
   0 | [L1][Gate Square]<====================== arrival from lift S5 ==================+
  -6 |        [Cistern] ↑6 kick-down ladder S2                   gorge floor: -35 (lethal, fog)
```

### Topology

```mermaid
flowchart TD
  L1["Lantern 1 (F0, 0 m) START"]:::cp
  GS["Gate Square F0 · int 2"]
  TL["Tanner's Lane bridge +10 · int 1"]
  DR["Dye-works roof F1 +6"]
  MK["Market Terrace F1 +6 · int 3"]
  MG["Gatehouse winch F1"]
  GA["Grate alley F1"]
  CI["Cistern F-1 −6 · optional · int 3"]
  SC["Hidden scaffold F1→+10.5 · optional"]
  BH["Burned house stairs"]
  RT["Rooftops +10.5 · archers · int 3"]
  L2["Lantern 2 · Chapel terrace F2 +12"]:::cp
  CG["Cloister garden +12"]
  BF["Belfry F3 +18 · mini-boss · int 4"]
  BW["Bell-ringer's Ledges · optional"]
  TB["Tower balcony +14 · reward"]
  RP["Ramparts F3 +18 · ballista · int 3"]
  RB["Raised bridge end +18"]
  BU["Buttress roof +13.5"]
  AP["Drain apron +8"]
  DM["Lantern 3 · Drain +8"]:::cp
  KS["Keep stair +8→+24"]
  KG["Keep gatehouse +24"]
  BA["BOSS · Bell Court +24 · int 5"]

  L1 === GS === TL
  TL -.->|↓drop 4m| DR
  DR === MK
  MK --- MG
  MG -->|shortcut S1: winch| GS
  MK --- GA
  GA -.->|↓drop 5m| CI
  CI -->|shortcut S2: kick-down ↑ladder| GS
  MK --- SC
  SC -->|↑ladder 4.5m| RT
  MK === BH === RT
  RT -.->|↓drop 4.5m| MK
  RT === L2
  L2 --- CG
  L2 === BF
  BF -->|shortcut S3: ⇅hoist| L2
  BF -.->|↓drop 3.5m| BW
  BW -.->|jumps| TB
  BW -.->|↓miss 3.3m| CG
  TB -.->|one-way door| MK
  BF === RP === RB
  RB -.->|↓drop 4.5m| BU
  RB -.->|↓drop 10m costly| AP
  BU -.->|↓drop 5.5m| DM
  AP --- DM
  DM === KS === KG
  KG -->|shortcut S4: lower bridge| RB
  KG === BA
  BA -->|shortcut S5: ⇅lift 24m| GS
  L2 -. vista .- BU
  L1 -. vista .- SC
  MK -. vista .- TB
  classDef cp fill:#fff3c4,stroke:#b08900
```
Thick lines (`===`) mark the critical path.

## 4. Spaces, in order

**1. Lantern 1, the Gate Ward foot (0 m).** A small walled landing at the end of the south road. The camera's natural pitch frames the keep and bell tower 24 m overhead (*look-up* moment). The bell tolls every 40 s, and that sound becomes the level's compass. From here you can also see two things you'll need later. The scaffold silhouette against the sky above the market roofline is the vista for hidden route H3. The cliff to the east is fogged, and in the intro a militia corpse tumbles into it so the lethal edge is taught on day one.

**2. Gate Square (0 m), 22 × 18 m.** Two militia stand facing away, so a first-timer can fight them one at a time or sneak along the north wall. The main portcullis to the market road is shut; its chain visibly runs up to a gatehouse on the next terrace, which tells the player that it opens from up there. A floor grate in the corner shows a lit cistern below with an item on a walkway: this is the second vantage for the optional cistern. The only open exit is the lit mouth of Tanner's Lane.

**3. Tanner's Lane (0 → +10 m).** A 4 m wide stepped lane rising to a stone bridge. The bridge is snapped in the middle. From the break, the market spreads out below and ahead (*look-down*/survey moment): stalls, the pot-thrower's lantern on a roof, the gatehouse. Directly below the broken railing is the dye-works lead roof at +6, a **4 m committed drop**, with a corpse and a glinting item on it. Dye smoke rises past it. This is the teaching beat: the landing is in full view, there is no enemy, and nothing else is going on. The dye roof walks flat onto the market terrace.

**4. Market Terrace (+6 m), about 30 × 24 m.** The first real fight: four militia among stall rows, with a pot-thrower on the roofs at +10.5 (high ground with a counter: the scaffold reaches it, and so does a rubble ramp at the north end). There are two approaches. You can go down the street lanes (5 m wide, stalls as LOS breakers, no closed corners), or along the awnings and roofs on the west side, where every edge drops 4.5 m back into the market. **Gatehouse winch (S1)** is in the south-east corner: turn it and the portcullis rises, linking you back to Lantern 1 in about 20 s. A broken grate in a side alley (**Grate alley**) breathes light and rats.

**5. Optional: the Cistern (−6 m).** Drop 5 m through the alley grate onto a crate stack at +1, then go down stairs into a vaulted cistern: dark, dripping, low ceilings (3.5 m), and the level's dread beat. Two rat swarms and one bloated militia. The reward is the item you saw from Gate Square plus a shield, the *Ward Warden's Kite*. A 6 m ladder at the far end is **kicked down (S2)** into Gate Square.

**6. Up to the roofs (+6 → +10.5 m).**
- **Main route:** through a burned house whose interior stairs come out on the roofs among two archers. The archers stand on separate roof islands, each reachable by a plank or a short 1.5 m hop (47%).
- **Hidden climb (H3):** behind a torn tarp at the back of a stall, a 4.5 m scaffold ladder you already saw from Lantern 1. It comes up behind the archers for a backstab.

Every roof edge over the market is a 4.5 m committed drop, which builds the "drops are free return trips" habit. The roofs end in a stair up to the chapel terrace.

**7. Lantern 2, Chapel terrace (+12 m).** A bonfire on high ground. From the terrace's east end the view runs south along the cliff to the keep. On the keep's east face you see **a lit drain mouth with a timber scaffold and a buttress roof above it**. This is the critical vista for the twist; the player doesn't know yet why it matters. The cloister garden to the side sits under the chapel roof.

**8. Belfry (+18 m), mini-boss: the Bell-ringer Knight.** A 14 × 14 m bell chamber with a 7 m ceiling and three hanging bells. You can fight the heavy knight on the floor, or climb the corner ladder to a bell beam at +22 and **plunge-attack** with a 4 m committed drop. Rewarding verticality here is fine because the fight is optional-feeling and one-on-one. After the kill, the **belfry hoist (S3)**, a counterweight lift, drops to the chapel nave next to Lantern 2. Through a broken louvre window you see a glint on a tower balcony across the chapel roof (H4).

**9. Ramparts (+18 m), about 70 m of wall-walk.**
- **Wall-walk:** 3.5 m wide. A ballista at the south tower fires down it: crank sound, then the bolt 2.5 s later. Merlons every 12 m give cover.
- **Inner gallery:** a parallel route under the wall-walk at +14, slower, with two militia, safe from the ballista. Stairs link the two levels at both ends.

The gorge side has a 1.3 m parapet everywhere. Clear the ballista tower crew (three militia and a captain) to reach the bridge.

**10. The raised bridge: Buttress Descent (+18 → +8 m). The twist.** The keep bridge is up, its chains taut and the gate dark. The railing on the east side is broken. Look over it and you see the buttress roof 4.5 m below with a corpse and glint, the scaffold and drain torchlight further down, and the gorge fog beyond: the place you saw from Lantern 2.
- **Standard route:** drop 4.5 m to the buttress roof (3 × 6 m), walk to its end, then drop 5.5 m onto the scaffold platform or the drain lip.
- **Skilful/fast route:** a second gap in the parapet lets you drop 10 m straight to the drain apron. It's costly: heavy damage, saves about 20 s.

The scaffold has a rail on the gorge side. The checked jump table for this sequence is in §6.

**11. Lantern 3 in the drain, the keep stair (+8 → +24 m).** You land, you light it, and the stress drops off. The keep stair is an empty spiral, 3 m wide, with the toll getting louder above. That is the calm before the boss. Halfway up, the **gatehouse lever (S4)** lowers the bridge, joining the keep back to the ramparts and Lantern 2 (bridge → ramparts → hoist: about 35 s). At the top is the fog gate.

**12. Boss: the Tolling Warden in the Bell Court (+24 m).** See §7.

**13. Keep lift (S5): +24 → 0 m in 12 s (2 m/s).** It opens in Gate Square beside Lantern 1, the payoff of the opening look-up.

## 5. Hidden vertical routes and shortcuts

**Hidden routes.** Each must pass the fairness rule: grammar taught, visible from a second vantage, something inviting you to the edge, and cheap to try.

| ID | Route | Type | Taught by | Second vantage | Edge invitation | Cost of trying | Reward / payoff |
|---|---|---|---|---|---|---|---|
| H1 | Lane bridge → dye roof, 4 m | **critical**, teach | itself (safe, empty) | market seen from the bridge | broken railing, corpse glint, dye smoke | none; committed drop to a visible roof | progress + consumable |
| H2 | Grate alley → Cistern, 5 m | optional | H1 | floor grate in Gate Square shows the lit cistern | light and rats through the grate | committed drop; S2 ladder returns you to L1 | shield + upgrade material, S2 |
| H3 | Scaffold ladder → rooftops, 4.5 m up | optional climb | ladders in the gatehouse | silhouette from Lantern 1 | torn tarp flapping, a ladder foot under it | none | backstab on the archers |
| H4 | Bell-ringer's Ledges (belfry window → ridge → chimney → balcony) | optional jump detour | H1, roof drops | balcony glint visible from the market (look up) and the belfry window | rope hanging out of the broken louvre | a miss falls 3.3 m into the cloister next to Lantern 2 | a talisman; one-way door back into the market |
| H5 | Buttress Descent, 4.5 + 5.5 m | **critical**, twist | H1, roofs, H4 | Lantern 2 terrace vista; drain torchlight | broken railing, corpse on buttress roof, torchlight, a crow | committed drops; Lantern 3 at the bottom | the keep |
| H6 | Parapet gap → drain apron, 10 m | optional, costly | H5 is beside it | same as H5 | blood smear on the apron | heavy damage | saves about 20 s |

H5 is the one risk in this design: it's a critical-path route that looks like a secret. It passes all four rules on paper, but it must be confirmed in playtest (§9). Fallbacks, cheapest first:
1. A chain hanging from the bridge stub down to the buttress roof.
2. An NPC or message at the bridge.
3. A visible ladder.

**Shortcuts.** Every one is opened from the far side.

| ID | Connects | Type | Opened from | Effect |
|---|---|---|---|---|
| S1 | Market gatehouse → Gate Square | portcullis winch | market side | L1 to market in 20 s |
| S2 | Cistern → Gate Square | kick-down ladder 6 m | cistern | optional loop |
| S3 | Belfry → Chapel nave | counterweight hoist 6 m | belfry, after the mini-boss | L2 to ramparts in 20 s |
| S4 | Keep gatehouse → ramparts | lower the bridge | keep side | L3 joins L2; the whole upper ward becomes a loop |
| S5 | Bell Court → Gate Square | lift 24 m | after the boss | the "above you all along" reveal |

*If you want a single bonfire:* cut Lanterns 2 and 3 and move S5's bottom station into the keep's lower stair, so the boss run-back is L1 → S5 (12 s) → stair (20 s). But S5 is then only usable after the climb, so first-run deaths in beats 8–11 cost 5–10 min. I don't recommend this for a 25-minute area.

**Vertical connections** (an AI nav link is needed wherever enemies should follow):

| ID | From → to | Type | Height | Band | Way | AI nav link |
|---|---|---|---|---|---|---|
| V1 | Lane bridge → dye roof | drop | 4 m | committed | one-way | yes (militia follow) |
| V2 | Grate alley → crates | drop | 5 m | committed | one-way | no (rats spawn below) |
| V3 | Cistern → Gate Square | ladder | 6 m | n/a | two-way after kick-down | yes |
| V4 | Market → roofs (scaffold) | ladder | 4.5 m | n/a | two-way | yes |
| V5 | Roofs → market | drop | 4.5 m | committed | one-way | yes (archers do not; deliberate) |
| V6 | Belfry ⇅ nave | hoist | 6 m | n/a | two-way | no |
| V7 | Belfry beam → floor | drop / ladder | 4 m | committed | two-way | knight: no (deliberate escape spot, but the knight's sweep reaches the ladder foot) |
| V8–V9 | Belfry window → ridge; ridge → cloister | drop | 3.5 / 2.5–3.3 m | committed | one-way | no |
| V10–V11 | Bridge → buttress → drain | drop | 4.5 / 5.5 m | committed | one-way | no |
| V12 | Bridge → drain apron | drop | 10 m | costly | one-way | no |
| V13 | Bell Court → pit gallery | drop / 2 stairs | 4 m | committed | two-way | **yes** (the boss must follow) |
| V14 | Bell Court ⇅ Gate Square | lift | 24 m | n/a | two-way after boss | no |

**Dead-zone traps to watch in blockout:** the tower balcony (+14) sits 8 m above the market, exactly on the damage threshold. Give it a 1.3 m balustrade on the market side so it can't be dropped from. Do the same for any +14 m gallery edge over the market (+6).

## 6. Jump specs (checked)

### H5 Buttress Descent: critical path twist

Header: critical route · Think (find it) / no Do · failure model B (Lantern 3 at the bottom) · tier 1 · discovered from the Lantern 2 vista plus the broken railing · camera hinted free.

| Kit | Value |
|---|---|
| units | m |
| player_width | 0.84 |
| player_height | 1.8 |
| damage_fall | 8 |
| lethal_fall | 15 |

| Move | Distance | Height |
|---|---|---|
| jump | 3.2 (assumed) | 0.8 (assumed) |

| Node | Role | Landing | X | Y | Z | Visible from |
|---|---|---|---|---|---|---|
| RB | start | 4x4 | 0 | 0 | 18 | |
| BU | | 3x6 | 0 | 5.5 | 13.5 | RB |
| AP | | 2x3 | −3 | 4 | 8 | RB |
| SF | | 4x3 | 0 | 10 | 8 | BU |
| DM | goal, checkpoint (L3) | 3x3 | 3.5 | 10 | 8 | SF |

| From | To | Move | Gap | Rise | Note |
|---|---|---|---|---|---|
| RB | BU | drop | 0.5 | −4.5 | committed, through the broken railing |
| BU | SF | drop | 0 | −5.5 | committed |
| BU | DM | drop | 0.5 | −5.5 | committed, straight onto the drain lip |
| RB | AP | drop | 0.5 | −10 | costly, optional fast route |
| AP → SF → DM | | walk | | | catwalk and plank |
| RB | SF / DM | blocked | | | 1.3 m parapet with merlons (the checker found these as 10 m jump-down skips at 87%; the parapet stops them) |

Checked by script: passes. The route is reachable, there are no softlocks, and every fall is banded. The only warning is the deliberate 10 m costly drop.

### H4 Bell-ringer's Ledges: optional detour

Header: hidden detour · Do (light) · failure model C (the cloister catches every miss) · target tier 3 · reward a talisman · discovered by the glint seen from the market and the belfry window.

| Node | Role | Landing | X | Y | Z | Visible from |
|---|---|---|---|---|---|---|
| BW | (belfry window sill) | 2x1.5 | 0 | 0 | 18 | belfry |
| RR | lead walkway on chapel ridge | 1.5x9 | 0 | 6 | 14.5 | BW |
| CS | flat chimney cap | 1.6x1.6 | 3.35 | 9.5 | 14.5 | RR, BW |
| TB | goal, reward, secret | 2.5x3 | 8 | 9.5 | 14 | BW, market, CS |
| CG | rest (cloister garden) | 10x8 | 4 | 6 | 12 | RR |

| From | To | Move | Gap | Rise | % of jump | Fail |
|---|---|---|---|---|---|---|
| BW | RR | drop | 0.75 | −3.5 | n/a | none (committed) |
| RR | CS | jump | 1.8 | 0 | 56% | fall CG, 3.3 m from apex |
| CS | TB | jump | 2.6 | −0.5 | 71% | fall CG |
| TB | market | walk | | | | spiral stair, one-way door |

Checked by script: passes. Tier estimate 3 (Medium). The hardest jump is 71%, every miss lands in the cloister 3.3 m below (committed, next to Lantern 2), and the skip scan found no unintended shortcuts. Both jumps are side-on to the camera (`across`), and nothing sits in the 100–130% "looks makeable" range. The return jump TB → CS (rise +0.5) is about 101%, so the balcony reads as one-way. Make that edge visibly impossible: put the balustrade on that side too.

## 7. Boss: the Tolling Warden, Bell Court (+24 m)

- **It tests the level's lesson:** reading edges and choosing to drop.
- **Arena:** a round keep-top court, **36 m diameter**. My assumptions: the Warden's longest committed reach is about 7 m (bell-hammer sweep), the roll is about 3 m, and camera clearance is about 3 m. Radius ≥ 7 + 2.5 × 3 + 3 ≈ 17.5 m.
  - A 1.3 m parapet runs all round, so there is no lethal edge in the fight.
  - Four 2.5 m-thick pillars at a 10 m radius hold a bell frame; the great bell hangs in the centre.
  - The floor is plain flagstone so telegraphs read cleanly.
  - Corners are chamfered and the ceiling is open sky.
  - **Readable on entry:** from the south fog gate you see the whole ring, the pillars, the bell and the Warden kneeling at it.
- **Phase 1 (100–55%):** hammer sweeps, overheads and a charge. Pillars break line of sight, but the charge goes through pillars, so they are not a safe camp.
- **Transition:** he tears the bell down through the floor. The centre collapses into a **10 m-wide pit to the gallery ring 4 m below** (committed drop, with stairs back up at north and south). The rumble and cracks are shown 3 s before the collapse. A 5 s low-threat beat follows while he drags the bell free.
- **Phase 2 (55–0%): the Toll.** He strikes the bell (2.5 s wind-up: hammer raised, bell hum, a dust ring on the floor) and a shockwave sweeps the **upper floor**. There are three answers:
  1. Hide behind a pillar. Each pillar cracks after two tolls, giving a budget of 8 blocks; expect about 5 tolls in phase 2.
  2. **Drop into the pit**, where the shockwave doesn't reach.
  3. Roll through it on frame-perfect i-frames, the skill answer.

  The pit is not a safe spot either: he follows with a downward slam (nav link V13) whose ground marker shows on the gallery floor.
- **Telegraphs** stay within normal camera pitch and are never colour-only. Each pairs a sound with a floor shape.
- **Run-back:** Lantern 3 → keep stair → fog gate, about 30 s, with no enemies on it.
- **After the kill:** the lift (S5) opens.

## 8. Beat chart

| # | Beat | Intensity | Emotion | New concepts | Choice | Expected deaths | Replay cost (s) | Checkpoint | Duration | Guidance cues |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Lantern 1, look up at the keep | 1 | awe | 0 | n | 0 | 0 | L1 | 0:45 | Keep framed overhead; bell tolls |
| 2 | Gate Square: two militia, portcullis shut | 2 | wary | militia | y | 0.3 | 15 | | 1:30 | Portcullis chain leads up; lit lane mouth |
| 3 | Tanner's Lane: survey, drop to dye roof | 1 | curiosity | ledge drop | n | 0 | 0 | | 1:15 | Broken railing; corpse glint; dye smoke |
| 4 | Market fight, pot-thrower on roofs | 3 | tension | roof enemies | y | 1 | 40 | | 2:30 | Thrower's lantern; stall lines to gatehouse |
| 5 | Winch opens portcullis (S1) | 1 | relief | 0 | n | 0 | 0 | | 0:30 | Lantern 1 visible through the bars |
| 6 | Optional Cistern, kick-down ladder (S2) | 3 | dread | 0 | y | 1 | 50 | | 4:00 | Light rising through the grate |
| 7 | Up to the roofs: burned house or scaffold | 3 | tension | ladder climb | y | 0.7 | 50 | | 2:30 | Smoke; scaffold silhouette |
| 8 | Lantern 2; vista of the keep buttress | 1 | relief | 0 | y | 0 | 0 | L2 | 0:45 | Lit drain on the keep face |
| 9 | Belfry mini-boss: Bell-ringer Knight | 4 | challenge | 0 | y | 1.5 | 30 | | 2:30 | Bell ropes; ladder to the beam |
| 10 | Hoist (S3); optional Ledges | 2 | curiosity | 0 | y | 0.3 | 20 | | 1:00 | Glint through the louvre |
| 11 | Ramparts under ballista; clear tower | 3 | pressure | ballista | y | 0.7 | 40 | | 2:00 | Bolt trails; crank sound |
| 12 | Raised bridge: Buttress Descent or 10 m drop | 2 | unease | 0 | y | 0.2 | 60 | | 1:30 | Broken railing; corpse; torchlight |
| 13 | Lantern 3; quiet keep stair; lower bridge (S4) | 1 | calm before | 0 | n | 0 | 0 | L3 | 1:00 | Toll louder above |
| 14 | Boss: the Tolling Warden | 5 | triumph | toll shockwave | y | 3 | 30 | | 3:00 | Court readable from the fog gate |
| 15 | Keep lift (S5) to Gate Square | 1 | aha | 0 | n | 0 | 0 | | 0:45 | Doors open beside Lantern 1 |

Checked by script:
- **Passes:** rest before and after both peaks, at most one new concept per beat, no stretch over 2 min without a choice, a checkpoint before every beat that expects 2+ deaths, no flat runs.
- **Fails the general 10 s expected-setback budget** in six beats (worst: the boss at 0.75 × 30 s = 22.5 s). That is deliberate for a Souls-like, and every beat passes a 30 s genre budget. If testers quit at the market or rooftops, the cheapest fix is opening S1 earlier, before the market fight.

## 9. Playtest plan

| Hypothesis | Pass if | Watch / log | If it fails |
|---|---|---|---|
| Players find the Buttress Descent unaided | ≥ 80% within 3 min at the bridge | time at RB; camera pitch over the railing; backtracking to L2 | chain from the bridge stub → message → ladder |
| The Tanner's Lane drop teaches "drops are safe here" | 0 hesitations > 20 s; players later drop off roofs voluntarily | hesitation time at the break; voluntary roof drops in the market | lower it to 3 m; add a second visible corpse |
| Players read drop heights correctly | no deaths from falls players expected to survive | fall height and damage per landing | adjust landing materials; remove any drop near 8 m |
| Scaffold is noticed from Lantern 1 | ≥ 50% notice, ≥ 30% use | gaze/camera at L1; scaffold use | stronger silhouette; tarp flapping in the wind |
| Bell-ringer's Ledges are found | ≥ 30% of explorers | entries through the louvre | hanging rope, brighter glint |
| Toll answers are discovered | players use a pillar or the pit after ≤ 2 hits | toll hits taken; pit drops | longer wind-up; a first toll that only cracks the floor |
| Duration | first-timers 25–30 min | per-beat timers, deaths per beat | cut the Cistern into a later revisit; trim the ramparts |

**Not modelled by any check:** enemy behaviour, the ballista timing (2.5 s), hoist/lift timings (S3 6 m, S5 12 s), the camera in the belfry, drain and keep stair, AI nav links (V1, V3–V5, V13 must be authored), and long downward views into the market and gorge (flag them for occlusion and streaming).

**Keep through the art pass:**
- Broken railings at H1, H5 and H6.
- Every glint and corpse cue.
- The scaffold silhouette.
- The drain torchlight seen from Lantern 2.
- Consistent lead-roof and timber landing materials.
- Gorge fog.
- Balustrades on the 8 m edges.
- Flat flagstone in the Bell Court.

Everything else is free to change.

---

### Appendix: verification
- `jump_links.py` on the Buttress Descent: PASS. Warnings: the intended 10 m costly drop, and two 10 m jump-down skips that are blocked by the parapet.
- `jump_links.py` on the Bell-ringer's Ledges: PASS, tier 3, hardest link 71%.
- `graph_check.py` on the topology: PASS. 24/24 spaces reachable, no softlocks, no dead ends, 9 loops; shortcut order S3 → S4 → S5 on the shortest route.
- `beat_lint.py`: FAIL on the default 10 s replay budget (6 beats), PASS with `--replay-budget 30`.
- All jump numbers use the assumed 3.2 m / 0.8 m kit. Re-run the checks once you've measured the real jump in a gap-ladder gym.
