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

| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| SA | start, checkpoint | 4x4 | 108 | 44 | 12 | | Sacristy bonfire BF2 on the Close |
| G | | 8.5x8.5 | 118 | 30 | 12 | SA | stump ground storey |
| F18 | | 8.5x4.25 | 118 | 32.125 | 18 | G | surviving north half of the +18 floor |
| L20 | | 1.5x1.5 | 121.5 | 27.5 | 20.5 | F18 | end of surviving stair flight, east wall |
| B21 | | 5x1.2 | 116.5 | 26.5 | 21 | L20, F18 | fallen bell-frame beam |
| L22 | | 1.5x1.5 | 114.5 | 29.5 | 21.5 | B21, F18 | west-wall stair landing, stair continues to +24 |
| F24 | | 8.5x8.5 | 118 | 30 | 24 | L22 | +24 storey, intact |
| C30 | | 8.5x1.5 | 118 | 33.5 | 30 | F24 | bell-chamber north ledge |
| BB | | 8.5x1.7 | 118 | 30.25 | 30 | C30 | bell-beam stub |
| CN | secret, reward | 8.5x2 | 118 | 26.4 | 30.5 | BB, SA | crown nest at the break |
| CR | rest | 36x3 | 142 | 49 | 18 | F24 | cloister-roof gallery, arena preview |
| CL | | 4x4 | 126 | 53 | 12 | SA, CR | Close below the cloister ladder |
| YD | goal | 40x38 | 144 | 30 | 12 | CR | Bell Yard boss arena |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| SA | G | walk | | | | | both | | stump west door |
| G | F18 | walk | | | | | both | | intact stair, west wall |
| F18 | L20 | walk | | | | | both | | east-wall stair to the break |
| L20 | B21 | jump | | | across | fall G | | | broken flight onto the bell-frame beam |
| B21 | L22 | jump | | | across | fall G | | | beam end to the west-wall landing |
| L22 | F24 | walk | | | | | both | | stair continues |
| F24 | C30 | ladder | | | | | both | | optional H4 |
| C30 | BB | jump | | | across | fall F24 | | | optional |
| BB | CN | jump | | | across | fall F24 | | | optional, the skill jump |
| F24 | CR | walk | | | | | both | | east breach, collapsed roof slope down |
| CR | CL | ladder | | | | | | | kick-down ladder S4: first visit it only goes down (kicked from the top) |
| CL | SA | walk | | | | | both | | |
| CR | YD | drop | | | | | | | commit into arena |
| CN | F24 | drop | | | | | | | drop back into the tower: the way out of the crown |
| BB | F24 | drop | | | | | | | step off the beam: same as a miss |
| BB | YD | blocked | | | | | | | bell-chamber wall |
| G | YD | blocked | | | | | | | stump east wall |
| F18 | YD | blocked | | | | | | | stump east wall |
| L20 | YD | blocked | | | | | | | stump east wall |
| B21 | YD | blocked | | | | | | | stump east wall |
| L22 | YD | blocked | | | | | | | stump walls |
| F24 | YD | blocked | | | | | | | stump east wall; the breach opens north-east onto the cloister roof only |
| C30 | YD | blocked | | | | | | | bell-chamber wall |
| CL | YD | blocked | | | | | | | yard gate, barred until the boss dies |
| CN | YD | blocked | | | | | | | crown parapet wall |
