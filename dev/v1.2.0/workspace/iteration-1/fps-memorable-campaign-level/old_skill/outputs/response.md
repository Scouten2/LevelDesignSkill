# METRONOME: a campaign level in an orbital shipyard

**The idea in one sentence:** a dreadnought's spinal gun test-fires down the slipway on a fixed beat, and each shot kills anything in its lane and permanently reshapes the yard. You start out fearing the beat, then you use it, then the ship turns to hunt you, and in the end you're the one pulling the trigger.

The moments players should come away describing:
1. The first shot, seen through glass. A tech doesn't get off the catwalk in time.
2. Baiting a shielded heavy onto a bridge just as the countdown hits zero.
3. Swinging a crane into the lane so the next shot cuts it down into the bridge you need.
4. A 400 m warship slowly turning its nose to follow you.
5. **Grappling into the muzzle of the gun that's hunting you**, then sprinting up the barrel while the accelerator rings light up toward you.
6. Firing the gun's last shot yourself, out through the mouth of the yard.

All six come from one rule ("it fires every N seconds"), and each one escalates it. That single rule is the level's concept, carried from start to finish (teach → develop → twist → conclude).

---

## 1. Why this concept (three were considered)

| | Concept | Topology / pacing | Riskiest assumption |
|---|---|---|---|
| **A, chosen** | **Metronome.** A periodic, telegraphed, lethal shot down a fixed lane rewrites the yard. Later the ship turns to track you, and at the end you control it. | Spine that crosses the lane repeatedly, then the barrel, then a finale arena. Pulse pacing | Players can read the tracking aim during the twist |
| B | Anchorless. The yard has been blown apart, and across the void the only grapple anchors are drones (enemy and construction). | Chain of drifting islands. Constant pressure | Drones reliably sit in grapple positions; void deaths feel cheap |
| C | Launch Day. Release three clamp arms in any order, then ride the hull out of the slip. | Hub and spoke with a finale ride | "Disable three things" is a stock structure; hard to keep 3D bearings in a hub |

I chose A for four reasons. It is specific to a shipyard (a ship being tested is the event). It gives the whole level one landmark and clock, the lane and the bow. It escalates naturally without adding new systems. And its biggest risk can be tested in greybox in a day: a timer, a kill volume and a rotating cube.

**Originality check.** A periodic laser you time your way past is an old pattern, and I'm keeping it on purpose. What's new here:
- The shot rewrites the architecture.
- The gun tracks you because the whole ship yaws in its cradle.
- You enter the weapon through its muzzle.
- You end the level owning the beat.

I avoided three nearby famous levels:
- Titanfall 2's Into the Abyss: no assembly line, nothing being built around you.
- Effect and Cause: no state swap.
- Mass Effect 2's Haestrom ("stay in the shade"): nothing like it here.

I also avoided the "locked-door arena with waves" cliché until the finale. There the waves are deliberate, because your weapon is the level itself.

---

## 2. Brief

- **Job in the arc:** a mid-to-late campaign showpiece. The player already knows every verb and enemy type. **Nothing about combat or movement is new; everything new is about the Metronome.**
- **Pillars:**
  1. *The beat is the law.* Every shot follows the same game-wide telegraph and lane rules.
  2. *The beat is a tool.* Every arena offers a way to make a shot work for you.
  3. *See it before you reach it.* The bow and the muzzle are visible from the first minute, and you arrive inside them.
- **Target emotions:** awe → nerve → cunning → dread → disbelief → panic → mastery → catharsis.
- **Target duration:** about 18 minutes for a first run (beat chart below), about 9 minutes for a speedrun.
- **Physics stays unchanged.** No low-gravity or zero-g section. The spectacle comes from the gun, not from new movement rules.

### Teaching inventory (one new idea per beat)

| Concept | Introduced (safe) | Developed | Twisted | Concluded |
|---|---|---|---|---|
| Metronome lane + telegraph | B1, behind glass | B2 fight beside it, B3 crossing | B8 lane tracks you | B12 you fire it |
| Timed lane crossing (high and fast vs low and safe) | B3, 37 s idle window vs 2.2 s crossing | B5 catwalk crossings | B10 the whole barrel is the lane | B13 walk/fly the cold lane |
| Heavies ignore the telegraph ("deaf in their helmets") | B4, scripted heavy dies on a lane bridge below you | B5 bait them | B8 enemies on towers die to aimed shots | B12 shoot the docks |
| Shots cut structures into routes | B1 baffle plate shatters; B5 cover breaks | B6 you choose which crane to cut | B8 towers lose their F2 decks | B12–13 final shot opens the mouth |
| Tracking aim (the ship yaws) | B8: first turn aims at a tower you're not on | B8 bait it to starboard | n/a | B12 you aim it |
| Shelter niches in the barrel | B9 silent bore mouth, timer not running | B10 three niches | B10: niche 2 is occupied by grunts | n/a |

---

## 3. Metrics (read these first, there's a problem)

**Your jump numbers contradict each other.** At UE's default gravity, a 120 cm apex needs about 485 cm/s take-off, which gives about 1 s of airtime per jump. At 650 cm/s that's about 6.4 m for **one** jump, not 5 m for two. Either gravity scale is around 5 or more, or air speed is capped well below sprint speed. Before blockout, **measure on a gap ladder** at walk and sprint (gaps from 2.5 m to 13 m in 50 cm steps).

I designed to your stated 500 cm as the conservative value, and made the design survive either answer: **every place the grapple is required is gated by height (a rise of 5 m or more), not width.** No double jump reaches 5 m, whatever the true distance is.

**Assumed values. Please replace them with values from your character BP:**
- Capsule: radius 42, half-height 96 → width 84 cm, height 192 cm, eye height about 170 cm.
- Double-jump rise: 200 cm reliable (240 max).
- Single jump: 280 cm.
- No mantle.
- Grapple: attaches to marked anchors only; pull speed about 20 m/s.
- Fall damage from 8 m; lethal from 20 m. The keel pit is a void, so lethal.

| Rule | Value | Derived from |
|---|---|---|
| Critical double-jump gaps | ≤ 375 cm (routine); first uses ≤ 200 cm | 75% / 40% of 500 cm |
| Never build a gap between | 5.0 and 6.5 m (looks makeable) | 100–130% of 500 cm |
| Gaps meant to be impossible | ≥ 13 m | clears even the 6.4 m-per-jump reading |
| Ledges reached by double jump | ≤ 140 cm | 70% of the 200 cm rise |
| No ledge-like edge between | 1.9 and 2.8 m | dead zone around the 240 cm max rise |
| Grapple-only ledges | rise ≥ 4–5 m | above any jump |
| Grapple links on the critical path | ≤ 18.75 m (routine); first uses ≤ 10 m | 75% / 40% of 25 m |
| Nothing anchor-like at | 23.3–28.8 m from a standing spot | −7% / +15% around 25 m; also ship an in-range reticle |
| **Grapple cooldown** | no critical route asks for a second grapple sooner than 5 s after the last | 4 s + 25% margin |
| Corridors / doors | ≥ 3 m combat corridors; doors 1.4 × 2.4 m | ≥ 2 × width; heavies' nav agent |
| Ceilings where you double-jump | ≥ 5 m | 192 + 240 + margin |
| Engagement distances | shotgun pockets 5–12 m; rifle lanes 15–40 m; nothing over 50 m except vistas | weapon roles |

**Floor planes (Range and arenas):**

| Floor | Height | Status |
|---|---|---|
| F0 deck | 0 m | |
| F1 gantries | +6 m | Safe: your head is at 7.9 m, or 10.3 m at the top of a double jump |
| F2 catwalks | +12 m | Lane level: standing here is inside the kill volume |
| Keel pit | below the deck lattice | Lethal, with red pit lights and no visible bottom |

Drops between floors:
- F1→F0 and F2→F1 (6 m) are *committed* drops.
- F2→F0 (12 m) is *costly*.
- Keep every authored drop clear of the 7.2–8.8 m band, so no drop is "maybe survivable".

---

## 4. The Metronome: game-wide rules (precious, never vary them)

| Phase | Duration | What the player gets |
|---|---|---|
| Idle | 37 s (Acts 1–2) | lane edge lights steady amber; countdown boards on the baffle stack and the towers |
| Telegraph | **6 s, always** | klaxon; lane-edge chevrons pulse at 2 Hz and **point out of the lane**; rising whine; muzzle glow; controller rumble ramps up |
| Beam | 2 s | kill volume active (+0.2 s lead); anything inside dies, enemies included |
| Afterglow | 3 s | cut edges glow; structures switch to their "cut" state |

- **Kill volume:** a box from the muzzle socket to the target, **14 m wide (Y ±7), Z +11 to +25 m** (12 m beam plus 1 m margin). Escaping from the dead centre takes 1.1 s at sprint, against a 6 s telegraph.
- Period by section:
  - Acts 1–2: 45 s.
  - The Turn: 28 s (8 s turn, 6 s telegraph, 2 s beam, 12 s hold).
  - Bore: 25 s.
  - Finale: you control it.
- **Unreal build:** one BP_Metronome actor with period, telegraph and target, and its kill volume attached to the muzzle socket. Cut states are authored mesh groups or level-instance swaps, not Chaos simulation.
  - Grunts and drones: an EQS / nav-area cost on the lane during the telegraph.
  - Heavies: ignore it (that's the rule players exploit).

---

## 5. Structure

The hall is 640 m long (X, from the mouth to the stern wall) and 200 m wide. The ship *Long Quiet* runs from X 220 (bow and muzzle) to X 620, and its cradle turntable is at X 330. The bore runs X 220–400 at Z +18 and is 10 m in diameter. The dorsal deck is at +45 m.

```mermaid
flowchart LR
    A0["Arrival dock · rest 1 · F1"] ==> A1["Observation deck · vista 1 · F1"]
    A1 ==> A2["Baffle Gallery · combat 3 · F0-F1"]
    A2 ==>|"stairs"| A3H["Calibration Walk · timed crossing 2 · F2"]
    A2 -.->|"↓drop 6m(one-way)"| A3L["Under-lane deck · guarded 2 · F0"]
    A3H --> O1["Lane Cage · optional armour · F2"]
    A3H ==> A4T["Port Tower vantage · F2"]
    A3L ==>|"grapple + jump climb"| A4T
    A4T ==> A5["Plate Yard · combat 4 · F0-F2"]
    A5 -->|"opened by 2nd shot"| O2["Workers' Shelter · secret · F1"]
    A5 ==> A6["Crane Cab · think 2 · F2"]
    A6 ==>|"crane A bridge (high)"| A7["Port Bow Scaffold · rest 1 · F2"]
    A6 -->|"crane B bridge (low)"| A8["Turn arena · combat 5 · F0-F2"]
    A7 ==> A8
    A8 ==> A8S["Starboard tower: bait AIM-S · F1-F2"]
    A8S ==> A9["Muzzle Arm · F1"]
    A9 -.->|"grapple into muzzle (one-way)"| A10["Bore mouth · rest 2"]
    A10 ==> A11["Bore run · timed 4"]
    A10 --> O3["Service tunnel · safe, slow"]
    O3 --> A11
    A11 ==>|"↑ladder 30m"| A12["Breech shaft · rest 2"]
    A12 ==> A13["Director deck · combat 5 · D0-D2"]
    A13 ==>|"after last shot"| G["Lighter pad · goal"]
    A13 -->|"⇅lift shortcut"| A7
    A7 -. vista .- A1
    classDef crit stroke-width:3px
    class A0,A1,A2,A3H,A4T,A5,A6,A7,A8,A8S,A9,A10,A11,A12,A13,G crit
```

**Plan view** (1 char = 10 m; port at the top; X from the mouth on the left, Y in metres; ship shown at its home aim):

```
      0         1         2         3         4
      0123456789012345678901234567890123456789012345
  -50 |..............k....Lw........................
  -40 |......TTTTPPPP.pp..ww........................
  -30 |....hhTTTTPPPP.pp....################^^^^^^##
  -20 BB...hhhh..PPPP.......################^^^^^^##
  -10 BB==cu===========d====::::::n::::::::::xDD^^##
   +0 BB==cu===========d====::::::::::::n::::xDD^^##
  +10 BBgg.......PPPP.......###########+####^^^^^^##
  +20 |.gg.......PPPP.ss....################^^^^^^##
  +30 |.gg.......PPPP.ss..WW........................
  +40 |.gg................Wm........................
  +50 |.oo..........................................
  +80 |a............................................
```

Legend (rows −100 to −60 and +60 to +70 are empty and omitted):
- `|` mouth curtain · `B` baffle stack · `a` arrival · `o` observation deck · `g` Baffle Gallery
- `=` firing lane · `c` Calibration Walk (F2) · `u` under-lane route (F0) · `h` high gantry · `T` Port Tower
- `P` Plate Yard · `k` Crane Cab · `p`/`s` P and S towers · `d` Donut tower
- `w`/`W` bow scaffolds · `m` muzzle arm · `L` lighter pad
- `#` hull · `:` bore · `n` niches · `x` breech · `D` director · `^` dorsal deck · `+` cradle pivot (drawn off-axis so it stays legible)

**Section A-A, Plate Yard at X 130, looking toward the ship:**

```
Z(m)   port                         LANE                          starboard
 +25   . . . . . . . . . ┌──── kill volume Y±7, Z 11–25 ────┐ . . . . . . . .
 +12   F2 ═catwalk═══════╪═══ crossings at X122 & X142 ════╪═══catwalk═ F2   (in lane: timed)
 +11                     └─────────────────────────────────┘
  +6   F1 ═gantry═══╗      F1 under-lane bridges (always safe)      ╔═gantry═ F1
   0   F0 ▓plates▓ ▓plates▓ ─────── deck lattice ─────── ▓plates▓ ▓plates▓ F0
 −60   ............ keel pit: lethal, red pit lights, no visible floor ..........
```

**Section B-B, Turn arena at X 170, looking toward the bow:**

```
Z(m)   P tower (Y−37..−27)        Donut (Y±6)          S tower (Y+27..+37)
 +12   [F2 deck: AIM-P band]   (F2 ring burnt out)   [F2 deck: AIM-S band]
  +6   [F1 deck]═══under-lane bridge══[F1 ring]══bridge═══[F1 deck]═══F1 bridge→ bow scaffold W → muzzle arm m
   0   F0 deck: grunts, heavies, cover blocks; always safe from shots
```

---

## 6. Beat chart (~18 min)

| # | Beat | Mechanic (stage) | Intensity | Emotion | New concepts | Choice | Expected deaths | Replay cost | Checkpoint | Duration | Guidance cues |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Arrival; first shot seen through glass, a tech dies on the catwalk | Metronome (show) | 1 | awe | metronome | n | 0 | 0 | CP1 | 1:00 | countdown board in view; bow framed by the deck window |
| 2 | Baffle Gallery: 6 unaware grunts beside the lane; shots keep firing | combat, lane (develop) | 3 | confidence | 0 | y | 0.3 | 15 | | 1:30 | vantage from the stairs; lane lights; F0/F1 flank |
| 3 | Calibration Walk: timed F2 crossing, or the F0 under-lane route past 2 grunts and a drone | lane crossing (intro) | 2 | nerve | lane crossing | y | 0.2 | 10 | | 1:00 | countdown at both ends; chevrons; stairs lit vs low door lit |
| 4 | Port Tower climb; a heavy dies on a lane bridge below | grapple rhythm, heavy rule (show) | 2 | curiosity | deaf heavies | y | 0.2 | 5 | CP2 | 1:15 | anchor lights; vignette framed from the plate |
| 5 | Plate Yard: lane cuts the arena; bait heavies onto the crossings | lane + heavies (develop) | 4 | cunning | 0 | y | 1 | 20 | CP3 | 2:30 | vantage from the tower; heavies enter on lit crossings |
| 6 | Crane Cab: swing crane A or B into the lane; the shot cuts your bridge | shot builds route (develop) | 2 | cleverness | shot-cut bridge | y | 0 | 0 | CP4 | 1:15 | two levers, two cranes in view; preview arcs on the floor |
| 7 | Cross; port bow scaffold; look back down the whole range | rest, vista | 1 | awe | 0 | y | 0.2 | 5 | | 1:00 | the bow fills the view; the range behind |
| 8 | The Turn: the ship yaws to track your tower; bait AIM-S | tracking aim (twist) | 5 | dread → defiance | tracking aim | y | 1.5 | 15 | CP5 | 2:30 | bow motion; aim light on the target tower; arm docking clamp glows |
| 9 | Grapple into the vented muzzle; silent bore mouth | muzzle leap | 2 | disbelief | 0 | n | 0.3 | 5 | CP6 | 0:45 | iris opens with a vent roar; anchor lights up |
| 10 | Bore run: rings fill toward you; 3 niches; niche 2 occupied | shelter niches (twist) | 4 | panic → triumph | shelter niches | y | 1.5 | 12 | CP7 | 2:00 | niche lights; ring fill; tunnel hatch at N1 |
| 11 | Breech shaft climb; take the director | player trigger (intro) | 2 | power | player trigger | n | 0 | 0 | CP8 | 1:00 | ladder light; cab screens show the towers |
| 12 | Director defence: aim at docking dropships and fire | Metronome (conclude) | 5 | mastery | 0 | y | 1 | 15 | | 2:30 | dock lights per tower; levers lit port/starboard |
| 13 | Last shot through the mouth; ride out down the lane | release | 1 | catharsis | 0 | y | 0 | 0 | CP9 | 1:00 | carrier silhouette in the mouth; lighter lights |

Plate Yard has a mid-fight checkpoint after wave 1, and the Director deck has one after wave 2. The script checked the rest around each peak, one new concept per beat, choice gaps, the replay budget and checkpoint coverage. The peaks climb 4 → 5 → 4 → 5 into the finale.

---

## 7. Spaces and encounters

**B1–B2, the Mouth.**
- You dock at F1, Y +85. The observation deck (Y +60) is 53 m from the lane centre, behind armoured glass.
- The first shot hits the baffle stack 30 m to your left: a plate glows, shatters, and a new plate slides in.
- The Baffle Gallery is X 20–40, Y +10..+50, on F1 over F0. It has low cover 1.0–1.1 m tall (below eye height, so you can shoot over it).
  - 6 grunts are working, unaware.
  - The gallery ends at a railing at Y +9, so shots keep firing beside the fight.
  - Grunts flee the lane on the telegraph: a free lesson.
- *3 s loop:* shotgun at 5–10 m. *30 s problem:* take the F1 balcony or flank along F0.

**B3, the first crossing.**
- **High route:** the F2 Calibration Walk at X 45. You're in the lane for 14 m, which is 2.2 s at sprint, inside a 37 s idle window.
- **Low route:** drop 6 m (committed) to F0 and pass under the lane past 2 grunts and a drone. It's safe from the beam but you have to fight.
- **Optional Lane Cage** (F2, X 60, inside the lane): an armour cell behind a 2 s interact. The countdown is visible, so the risk is honest.

**B4, Port Tower.** Both routes meet at the F2 vantage over the Plate Yard. The low route goes:
1. Grapple 12.5 m to the F1 deck.
2. Walk 20 m (this spacing is what clears the cooldown).
3. Double-jump a 3 m gap onto a hanging hull plate.
4. Grapple to the F2 lip.

If you miss the jump you fall 5 m onto a catch ledge with a ladder back up. The high route is one 11.3 m grapple off the F2 gantry. From the plate, you watch a heavy march across a lane bridge below and get cut down.

**B5, Plate Yard** (X 115–150, Y ±40; three floors; section A-A):
- Upright hull plates are your cover.
- The lane runs through at F2. Two catwalk crossings (X 122 and X 142) sit inside it.
- In-lane cover breaks with each shot. The X 142 crossing collapses on shot 2, which narrows the routes.
- Wave 1: 5 grunts plus 1 heavy on the starboard side.
- Wave 2: 1 heavy, 3 grunts and 2 drones from the starboard door.
- The heavies advance across the crossings toward you, so being on the port side when the countdown ends kills them.
- Approaches:
  - Snipe from the F2 vantage (rifle lanes of 30–40 m across the lane).
  - Go low through the F0 plate maze (shotgun).
  - Bait the heavies.
- **Not locked.** You can run for the Crane Cab, but the survivors follow you.
- Shot 2 also burns open the **Workers' Shelter** (secret: rifle mod and the yard crew's story).

**B6, Crane Cab** (X 150, F2):
- Two levers each swing a crane arm into the lane; the next shot cuts it into a bridge.
- **Crane A** gives a high bridge to the port bow scaffold. That's a rifle approach to the Turn, with a vantage.
- **Crane B** gives a low bridge onto the Turn arena floor: a shotgun flank, with no vantage.
- Pick one. The other crane stays as set dressing.

**B8, The Turn** (X 155–205; section B-B):
- The ship yaws up to about 11° around the X 330 turntable, aiming at **P tower, Donut (home) or S tower**, depending on which tower zone you're in when a turn starts.
- If you're on the F0/F1 floor, it aims home. The floor is always safe, but it holds the grunts and heavies, while the towers give height and are what gets shot.
- Each aimed shot shears that tower's F2 deck, killing its occupants and permanently changing the arena.
- **First turn is scripted:** it aims at P tower while you're on the bow scaffold, so you see it safely once.
- **The way out:**
  1. The starboard Muzzle Arm (on scaffold W) is the muzzle's service dock.
  2. Only at AIM-S does the muzzle lip swing within 17 m of it.
  3. The muzzle **iris opens to vent for 12 s after each shot**. That is your grapple window, and the anchor is live only while the iris is open.
  4. So: stand on S tower when a turn starts → drop to its F1 (committed 6 m) or take the bridge → walk the arm → after the beam, grapple in.

Timeline (assumes you're on S tower when the turn starts):

| t (s) | Ship | Player |
|---|---|---|
| 0–8 | yaws to AIM-S | leave S tower F2 (drop or bridge) |
| 8–14 | telegraph | walk the 30 m bridge (4.6 s) to the arm |
| 14–16 | beam: S tower F2 sheared | safe on the arm, 17 m to the side of the muzzle |
| 16–28 | iris open, anchor live | grapple 18.5 m into the muzzle (window 12 s; needs about 1 s) |
| 28+ | yaws back home | missed it? Go back to S tower and bait again (costs time, not a death) |

**B10, the Bore** (180 m long, 10 m diameter, flat rail bed 4 m wide):
- The timer starts only when you pass ring 1; the bore mouth is a quiet beat.
- Rings light up in sequence from the breech toward you over 6 s.
- Shelters:
  - **N1** at 60 m.
  - **N2** at 120 m: a 10 × 8 m service bay **holding 3 grunts**. The beam drives you into a shotgun fight.
  - **N3** at 175 m: the breech shaft.
- Each segment takes about 9–11 s at sprint, against a 23 s window (40–48%).
- Segment 3 has 60 cm ring lips (single jump, 50%) and two coil conduits (slide under, 1.2 m clearance).
- **Service tunnel** from N1 to N2's back door: 1.4 m wide, about 85 m with two ladders, about 20 s, safe. It flanks the N2 crew. This is a real choice, and it doubles as an accessibility route.

**B12, Director deck** (dorsal hull at +45 m, 60 × 50 m):
- Layout:
  - Director cab in the centre, raised 4 m, with the trigger inside.
  - P and S aim levers 44 m apart at the rails.
  - Sensor masts at +10 m as grapple high ground.
  - Low cover around the cab.
- Each aimed shot is a loop: pull a lever (8 s turn), run to the cab (about 3.4 s), fire (6 s charge). The distance between levers and trigger is what keeps you moving.
- Waves:
  - W1: dropship at P, 4 grunts, plus 2 drones on the deck.
  - W2: dropship at S, a heavy and 4 grunts, plus 3 drones.
  - W3: both docks at once. Choose one; the other side's boarders climb the bow and reach you.
- Then the enemy carrier slides across the mouth. Aim home and fire. The beam runs the whole range, through the baffle stack and the curtain, and guts the carrier.

**B13.** A lighter comes in through the hole and picks you up at the port scaffold. On the way out down the lane, you see every scar the off-axis shots cut into Act 1 spaces. The exit lift back down to F0 stays open for collectible cleanup until you step on the pad.

---

## 8. Grey description test (no art words)

A 200 m range on three floors (0, 6, 12 m). A 14 m lethal band at 11–25 m height switches on for 2 s every 45 s, with a 6 s warning. It kills enemies too. Slow shielded enemies don't avoid it.
- The player crosses it high (fast, timed) or low (safe, guarded).
- They fight a two-sided yard where only the 12 m crossings are exposed.
- They choose which of two arms the band will cut into a high or low bridge.
- Then the band's source rotates to aim at whichever of two towers the player stands on, destroying that tower's top deck. The player must bait it to one side to open a 12 s grapple window into the source itself.
- They run 180 m through the band's interior between shelters, one of them occupied.
- Finally they control the aim and timing to clear three docking points.

There's a decision or a changing threat in every space, so the layout carries the level before any art.

---

## 9. Precious list (art must not change these)

- Lane width and heights (Y ±7 m, Z 11–25 m), and every floor at 0 / 6 / 12 m.
- The telegraph: same 6 s, chevrons, sound and rumble everywhere.
- Countdown boards visible from every crossing.
- Iris-open state and the anchor light on the Muzzle Arm.
- Muzzle-to-arm distance at AIM-S: 17–18.5 m (reads clearly out of reach at home aim).
- Ring-fill direction in the bore; niche lights.
- Grapple anchor look; nothing anchor-like in the 23–29 m band.
- No ledge-like edges at 1.9–2.8 m.
- Bow and muzzle silhouette visible from B1, B3, B4, B5 and B7.

**Flexible:** hall walls, plate dressing, hull detail away from the muzzle, lighting mood outside the lane.

## 10. Accessibility hooks

- **Second channels for the telegraph:** audio, motion (chevrons), haptics, plus a countdown that doesn't rely on colour. Check it in greyscale.
- **Metronome assist:** telegraph extended to 10 s and periods ×1.5. On the lowest preset, a shot does heavy damage and knocks you out of the lane instead of killing you.
- **Grapple:** an in-range reticle; traversal-assist tags on the Port Tower jump and the muzzle grapple.
- **Ledge guards** on keel-pit edges along the critical path.
- **Bore service tunnel** is a no-timing route to N2. Nav-assist goal points on every beat.
- **Photosensitivity:** one beam per cycle (well under 3 flashes per second), but the beam fills a large part of the screen. Cap its luminance jump and avoid saturated-red full-screen flashes. Run a Harding/FPA-style test at G4.
- **Motion:** the yawing ship is slow (about 1.4°/s). Keep camera shake from shots off for players who disable shake.

## 11. Risks, playtest hypotheses, kill criteria

| # | Hypothesis | Measure | Kill / change if |
|---|---|---|---|
| H1 | Players learn the lane rule without text by the end of B3 | lane deaths in B3; can they explain it afterwards | > 0.3 lane deaths per player → longer B1 demo, second vignette |
| H2 | Players discover heavy-baiting in B5 | % who kill at least one heavy with a shot | < 25% after two cue iterations → add a second vignette or cut the "deaf heavy" rule |
| **H3 (riskiest)** | Players read the tracking aim and get AIM-S | median time in B8; lane deaths | median > 5 min or > 2 lane deaths per player after two iterations → make the arm reachable at every aim (drop the bait) |
| H4 | The bore is tense but fair | deaths per segment; % who find the tunnel | > 1.5 deaths at N2 → N2 crew starts unaware |
| H5 | It's memorable | unprompted recall in post-session interviews | < 60% name the muzzle leap or the Turn → the spectacle needs more framing (audio, camera space), not more content |

**Cut list if you're over scope** (cheapest loss first): the Lane Cage, then the Workers' Shelter, then crane choice B (keep a single scripted crane), then the Director deck's third wave.

## 12. Blockout order for next week

1. **Day 1, metrics gym.** Settle the jump contradiction; measure grapple pull speed and the real cooldown feel; test the AI nav agent for heavies.
2. **Day 1–2, BP_Metronome.** Timer, telegraph, kill volume, cut-state swap. Use it in a bare corridor.
3. **Day 2–3, the Turn arena (the riskiest part).** A rotating box "ship", three towers, the arm and the iris window. Test H3 with 3–5 people who haven't seen it before building anything else.
4. **Day 3–4, the Bore.** Then the Plate Yard, then the rest of the Range, the Director deck, and the Mouth last.
5. Keep at least 5 m of clearance between the swung hull and the bow scaffolds at full yaw (check against the real hull mesh). Flag the 600 m sightlines and the moving ship for an HLOD/streaming review early.

---

### Appendix: what was checked

- **Topology (graph check script):** the goal is reachable and every space is reachable. No softlocks. The key order is crane cut → AIM-S → muzzle → carrier down → exit. Both optional dead ends pay off (armour cell, rifle mod). Both crane bridges are modelled as open; in game you get one, and both lead to the Turn arena.
- **Beat chart (beat lint script):** every check passes (rest around peaks, peak runs, new concepts, choice gaps, replay budget, peak vs replay, checkpoints, flat stretches).
- **Port Tower jumps (jump-link script):**
  - Low route passes. The hardest link is 70% (a 3 m double jump). Grapples are at 55% and 21%. The miss lands on the catch ledge (committed fall). No skips.
  - High route passes with a 45% grapple. The first draft had an 85% grapple, so I lengthened the gantry by 10 m.
- **Muzzle Arm (jump-link script, two ship states):**
  - At AIM-S: a 74% grapple with a 12 s window. Passes.
  - At home aim: the same link sits at 155% of range, so it reads clearly as unreachable.
- **Not modelled by any script (hand-calculated; confirm in greybox):**
  - Grapple cooldown spacing: about 5.1 s between the Port Tower grapples. Re-check if the F1 deck gets shorter.
  - All Metronome timings, ship yaw and AI behaviour.
  - The window times in the Turn and Bore tables, which assume your stated 650 cm/s sprint.
