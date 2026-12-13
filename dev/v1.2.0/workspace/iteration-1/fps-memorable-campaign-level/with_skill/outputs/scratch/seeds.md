# Stage 0 seeds (written before reading any examples beyond ideation.md format)
Game: SP sci-fi FPS, UE5. Verbs: sprint 650, slide, double jump (120cm each, ~500cm run dist), grapple 25m/4s CD, shotgun, rifle. Enemies grunts, shielded heavies, drones. Setting: orbital shipyard.

1. [verb mutation, med] Grapple pulls light objects to you, you to heavy ones: yank hull plates into place as cover.
2. [mechanic pair grapple x drone, high] Grapple a drone and get towed by it.
3. [mechanic pair grapple x heavy, high] Grapple rips the heavy's shield away.
4. [space does action, med] Assembly line moves the arena through stations (weld, paint, pressure test).
5. [setting-native, med-low] Spin-gravity ring: gravity grows with radius; climb toward hub = lighter; jumps and grapple change by altitude.
6. [setting-native, low] Orbital day/night terminator every N min: in shadow, optics/sensors fail.
7. [setting-native, low] The ship is assembled around you: open truss (grapple) becomes closed hull (shotgun CQB) as stations pass.
8. [outside-domain sluice, med-high] Pressurise/vent bays like canal locks; vacuum = silence, decompression pull.
9. [state/time, med] Hangar vents and refills on a cycle; grunts can't follow into vacuum, drones can.
10. [role reversal, med] The yard's QA system flags you as a defect and the whole facility tries to "scrap" you.
11. [scale, med] Reveal you're inside the unfinished 3 km hull itself.
12. [rhythm, med] Rivet hammers and mass-driver launches fire on a fixed cadence; cross on the beat.
13. [AI as tool, med] Neutral cargo drones carry plates on routes; grapple them as moving anchors.
14. [information, low] Blueprint hologram shows geometry that will exist in 60 s; plan around future floors.
15. [constraint, high] Zero-g section: no jumping, grapple only.
16. [player memory, low] Pass the same drydock three times; ship at frame -> hull -> launched (empty void you cross).
17. [emotion: vertigo, high] Open truss over the planet; falling = drifting away forever.
18. [goal-derived, med] One idea that exercises double jump + grapple + both guns + all 3 enemies: gravity that varies by place.
19. [outside-domain orrery, low] Gantry arms orbit the drydock like an orrery; their positions decide which grapple lines exist.
20. [verb mutation, low] Ride a hull plate on a crane as it is slotted; once welded it becomes fixed cover.
21. [space does action + information, low] "Up becomes down": in a spinning ring, the far spoke beyond the hub is 'down' -- climb one tower, fall down the other.
22. [AI asymmetry, low] Workers/enemies wear mag boots and stay on floors; you don't -> the lighter it gets, the more you own the air.

Lenses used: verb mutation, mechanic pair, space-does-it, setting-native, outside-domain, state/time, role reversal, scale, rhythm, AI-as-tool, information, constraint, memory, emotion, goal-derived (15).

## Cull (V1-V8)
- 15, 17: V1 cliche (generic zero-g / vertigo); kept only as parts of a larger idea.
- 2, 3: high typicality grapple tricks; also need new grapple behaviour (V8). Dropped.
- 4/7: V1 nearest = Titanfall 2 "Into the Abyss" assembly line. Dropped as core.
- 6, 8, 9: legs ok but mostly hazard/timer; V3 weak for grapple/jump.
- 12: train/cadence cliche.

Finalists developed in parallel:
A. "Gravity is altitude" (5+21+22+18): spin ring; gravity bands 1.0/0.75/0.5/0.25/0 by radius; enemies mag-booted. Climb spoke A, cross the zero-g hub, fall down spoke B. V1 nearest: zero-g sections (Dead Space/Prey) and Halo-style ring vistas; different: a continuous gradient the player travels as the level's spine, and the reversal past the hub. V2 jump/grapple/drones. V3 yes. V4 bound to ring geometry. V5: teach (jumps float as you climb), develop (mag-boot grunts pinned, you own air), develop2 (0.25g: 20 m jumps, drones at parity), twist (hub: enemies on every wall; drop the engine), twist2 (up becomes down: fall, getting heavier), conclude (1 g finale, heavy again). V6 invariants ok. V7 grey: yes. V8: per-deck GravityScale triggers cheap; hub needs a seam trick.
B. "Crane orrery" (19+20+1+13): gantry arms carry plates on cycles; hijack consoles to reroute plates = build your own bridges and cover. V1 nearest Clockwork Mansion (lever rebuilds house). Legs: ride plate, moving cover vs heavies, enemy controls cranes, assemble a bridge mid-fight. V8: medium-heavy (many moving parts, AI cover updates).
C. "Tomorrow's floor" (14+16): blueprint hologram previews geometry that the yard will build in 60 s; the drydock visited three times at three build stages. V1 nearest Effect and Cause (two states). V5 ok; V6 risk (unreadable timing); V8 heavy (three versions of a big space).
Chosen: A. Reason: changes every verb the user listed (jump, grapple, slide, both guns via range/height) without new systems; signature moment is setting-native physics (a real spin station); cheapest proof is one greybox tower with 4 trigger volumes.
