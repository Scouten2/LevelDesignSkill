# Level 4 - "The Aqueduct" (blockout v3)

Game: third-person action-adventure. Player verbs: run (6 m/s), jump (1.2 m high, 3 m long), climb marked ledges, melee combo, dodge roll, bow (12 arrows max), and a water-whip that pulls levers and enemies from up to 10 m (unlocked in level 3).
Target length: 15 minutes. Measured average in playtest: 17 minutes.

## Layout (in order, every connection is a single door or corridor)
1. Entrance hall, 20x20 m. Cutscene: NPC says the reservoir valve is broken and we must reach it.
2. Corridor A, 60 m long, 3 m wide, no enemies. (~12 s walk)
3. Room 1, 25x25 m flat square. 4 melee grunts spawn when you enter; doors lock until they die.
4. Corridor B, 50 m long.
5. Lever room: pull a lever with the water-whip (the lever is 4 m away, directly in front of the door). Door opens.
6. Corridor C, 70 m long, a slow-opening gate at the end (8 s wait).
7. Room 2, 25x25 m flat square, same mesh as Room 1. 4 melee grunts + 2 archers on the floor. Doors lock.
8. Side branch off Room 2: 40 m corridor to a dead end with 5 arrows on the floor. Walk back.
9. Corridor D, 60 m.
10. Room 3, 25x25 m flat square. 6 melee grunts. Doors lock.
11. Valve room: whip the valve (4 m away). Cutscene: water flows. Level ends.

## Playtest notes (8 players)
- "Felt like the same room three times."
- 6/8 never used the bow in this level. 7/8 used the water-whip only on the lever and valve.
- 3/8 asked "where am I going?" in corridor C (they couldn't see the valve or the reservoir at any point).
- Deaths: avg 0.6, almost all in Room 3.
- Nobody went down the side branch twice; 2 players said "that was pointless".
- Several players said the level "doesn't feel like an aqueduct" - you never see water until the last cutscene.

## Constraints
- Art kit: aqueduct arches, water channels, stone platforms, wooden scaffolding, sluice gates.
- Enemy roster available: melee grunt, archer, shield bearer (new, not yet introduced anywhere).
- No new player abilities. Water physics: we can raise/lower water in channels via sluice gates (scripted, already supported).
- Must end at the valve room.
