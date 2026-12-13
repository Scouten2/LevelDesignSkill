# Stage 0 seeds (written before reading any example levels)
Game: top-down grid, 4-dir movement, single avatar, no mechanic yet. Brief: fresh core, 5 levels, aha in L5, <=12x12.

1. [space does it] stepping on a pivot rotates the whole room 90deg around you - medium
2. [verb mutation] you pull every object in your row toward you (magnet) - high
3. [state/time] your footprints harden into walls after N steps (snake trail) - high
4. [information] you can only walk on lit cells; your lantern lights 1 cell ahead - medium
5. [outside-domain: tether] a rope trails from the last post you touched; it blocks you - medium-low
6. [constraint] you never stop moving (ice) - high
7. [player memory] your previous attempts replay as ghosts that press plates - high
8. [mechanic pair] mirror twin moves opposite - high
9. [setting-native: tide] water rises one notch every N steps - medium
10. [scale] the level is inside a tile of itself - high (Parabox)
11. [outside-domain: paper] the map folds along a crease, halves overlay - medium (V1: Paper Trail 2024)
12. [sound/rhythm] hedges toggle on a beat - medium
13. [role reversal] you are the box; walls slide into you - medium
14. [light/shadow] a fixed sun; your shadow is a second pawn that presses plates - medium-low
15. [outside-domain: plough/turf] close a loop of twine and the ground inside turns over: hedge<->lawn - LOW
16. [space does it] walking off a row's edge shifts the whole row (Rubik) - medium
17. [emotion: smugness] the exit is behind you the whole time - low (not a mechanic)
18. [constraint+information] you can only see cells enclosed by your rope - low

Cull (V1-V8):
- 15 kept (nearest: Qix enclosure / Slitherlink loop-drawing / whole-level ink inversion; differs: player-drawn LOCAL inversion on a top-down walker; V5 legs: dissolve a hedge, cost of enclosing lawn, chain loops, invert a whole maze). Merged with 5 (rope blocks you -> loops need a walkable ring).
- 14 runner-up (shadow pawn): V5 legs ok, but readability risk with sun angles.
- 1 runner-up (rotating room): V1 nearest = many rotate-the-world games.
- 11 dropped: V1 Paper Trail.
