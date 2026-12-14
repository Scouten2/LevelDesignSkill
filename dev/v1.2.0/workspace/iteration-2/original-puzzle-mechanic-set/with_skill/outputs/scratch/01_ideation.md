# Stage 0 ideation (scratch)
Verbs available: walk 4-dir on a grid (top-down). No push allowed in final pick (user: no Sokoban clone).

Seeds (lens, typicality):
1. Pull instead of push (verb mutation, high) -> veto V1 (pull-Sokoban exists)
2. Every tile you leave becomes wall (constraint, high) -> one-line puzzles cliché
3. Ghost replays your last N moves (state/time, medium) -> echo games exist
4. Rake: your walked trail becomes a conveyor for stones (space does it, low) -> hard to read stone start states
5. Lantern light makes pits solid; your body casts a shadow that drops the bridge ahead of you (info/emotion, low)
6. Stones slide toward you along line of sight every step: you are the magnet (verb mutation / space does it, medium)
7. Tug-of-war weight: whichever side is lighter flies; you weigh 2, a stone 1 (outside-domain: tug of war, low)
8. Statues move only when you aren't facing them (AI as tool, medium) -> weeping-angel trope
9. Mirror twin on a reflected board (state, high) -> veto
10. Ice / slide until wall (constraint, high) -> veto
11. Swap places with what you bump (verb mutation, medium) -> reduces to pull
12. Sheep flee from you (AI as tool, medium)
13. Bars that let magnetism through but not bodies (setting-native: a lodestone mine with grates, low)
14. Recursion / enter blocks (scale, high) -> Parabox, veto
15. Tiles flip colour each step (state/time, medium)
16. The exit is iron too (rule broken once, low) -> unfair without setup

Cull, 3 finalists:
- A Lodestone (6+7+13): you never touch stones; every step, whatever is in your row/column comes to you, unless it outweighs you, in which case YOU fly to it over pits. Nearest cliché: Zelda hookshot/magnesis (reframed: it's automatic and weight-ruled, and it applies to everything in line). Legs: fill pit by pulling across; park stones against bars; pairs tie; idols fly you; 3 stones = homemade idol.
- B Lantern bridges (5): light holds up pits; your body is a shadow. Legs: cross toward light, cross beams, your shadow drops bridges, leapfrog lanterns. Weak on manipulation; runner-up.
- C Rake (4): your path is a program stones later follow. Strong fantasy, unreadable start states; runner-up.
Chosen: A. Signature moment: "There's no idol in the last level, so you line up three stones yourself and they yank YOU across the chasm."
Wrong model for L5: fill the chasm with stones (4 wide, only 3 stones = almost).
Failure mode: chaos (everything moves every step) -> countermeasure: pulls only along straight lines, only the nearest thing, resolved instantly and always the same way; strain animation for ties.
