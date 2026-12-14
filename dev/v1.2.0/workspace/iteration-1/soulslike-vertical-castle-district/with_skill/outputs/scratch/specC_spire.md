## Kit

| Kit | Value |
|---|---|
| units | m |
| player_width | 0.84 |
| player_height | 1.8 |
| damage_fall | 8 |
| lethal_fall | 15 |
| fall_from | apex |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 3.0 | 0.9 | | | |
| sprint_jump | 4.2 | 1.0 | | | |

## Nodes

Fallen tower: 7.5 m square section, lies along X from x=50 (crown end) to x=110 (base end); underside z = 0.2*(x-50); top face = underside + 7.5; inner floor = underside + 0.75.

| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| BM | start | 20x30 | 30 | 30 | 0 | | Bell Market plaza (hoist S1 here) |
| SP0 | | 4x7.5 | 52 | 30 | 7.9 | BM | top of the crown ramp (the spire's own point, 20 deg) |
| SPW | | 12x7.5 | 60 | 30 | 9.5 | SP0 | spine walk |
| WE | | 3x7.5 | 66 | 30 | 10.7 | SPW | spine at window W2 (spine collapses beyond x=70) |
| IN1 | | 3x3 | 66 | 30 | 5.95 | WE | rubble mound under W2 inside the tube |
| T1 | | 20x6 | 80 | 30 | 6.75 | IN1 | tube interior (walk on the wall) |
| BW | | 8x6 | 97 | 30 | 10.15 | T1 | bell wedge; floor crack at x 95-99 |
| TB | | 1.2x22 | 97 | 31 | 5.3 | BW | Guildhall tie-beam, y 20-42 |
| MG | secret, reward | 16x3 | 100 | 43.5 | 5.3 | TB, GH | minstrels' gallery (H3) |
| GH | | 16x24 | 100 | 30 | 0 | TB | Guildhall floor |
| RR | | 4x4 | 104 | 20 | 6 | GH | top of rubble ramp at the crushed east wall |
| SA | goal, checkpoint | 4x4 | 108.5 | 20 | 12 | RR | Sacristy bonfire BF2 |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| BM | SP0 | walk | | | | | both | | crown ramp |
| SP0 | SPW | walk | | | | | both | | |
| SPW | WE | walk | | | | | both | | |
| WE | IN1 | drop | | | | | | | window W2 drop onto rubble mound |
| IN1 | T1 | walk | | | | | both | | |
| T1 | BW | walk | | | | | both | | hatch doors in two storey walls |
| BW | TB | drop | | | | fall GH | | | through floor crack onto tie-beam |
| TB | GH | drop | | | | | | | |
| TB | MG | walk | | | | | both | | beam walk, optional |
| MG | GH | drop | | | | | | | plunge opener |
| GH | RR | walk | | | | | both | | rubble ramp |
| RR | SA | ladder | | | | | both | | 6 m ladder |
| BW | GH | blocked | | | | | | | the crack sits right over the beam; a miss is the fall GH |
| SPW | IN1 | blocked | | | | | | | tower's top face: only window W2 opens |
| SPW | T1 | blocked | | | | | | | tower's top face |
| WE | T1 | blocked | | | | | | | tower wall |
| T1 | GH | blocked | | | | | | | tower underside, intact at x 70-90 |
| BW | RR | blocked | | | | | | | tower side wall |
