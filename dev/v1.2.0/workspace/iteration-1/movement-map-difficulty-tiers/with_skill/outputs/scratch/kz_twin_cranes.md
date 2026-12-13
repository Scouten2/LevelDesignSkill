# Hard kz_twin_cranes

## Kit

| Kit | Value |
|---|---|
| units | u |
| player_width | 32 |
| player_height | 72 |
| damage_fall | 210 |
| lethal_fall | 655 |
| fall_from | apex |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 240 | 56 | | | |
| cj | 240 | 65 | | | yes |

## Nodes

| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| S | start | 256x256 | 0 | 0 | 0 |  | start pad at the foot of tower A |
| A1 |  | 64x64 | 0 | 276 | 60 | S | scaffold ledge |
| A2 |  | 64x64 | 48 | 528 | 60 | A1 | scaffold ledge |
| A3 |  | 64x64 | 48 | 710 | 120 | A2 | scaffold ledge |
| A4 |  | 64x64 | 0 | 894 | 180 | A3 | scaffold ledge |
| A5 |  | 48x64 | 0 | 1148 | 180 | A4 | pipe end, 48 wide |
| CP1 | checkpoint | 192x192 | 0 | 1396 | 212 | A5 | tower A deck |
| B1 |  | 64x96 | 378 | 1396 | 116 | CP1 | tower B beam, 96 lower |
| B2 |  | 64x64 | 378 | 1128 | 116 | B1 | sinking board |
| B3 |  | 64x64 | 410 | 874 | 116 | B2 | sinking board |
| B4 |  | 64x64 | 378 | 638 | 132 | B3 | sinking board |
| B5 |  | 128x128 | 378 | 442 | 132 | B4 | ladder foot |
| B6 |  | 128x96 | 378 | 330 | 388 | B5 | top of ladder |
| B7 |  | 64x64 | 378 | 130 | 448 | B6 | collared ledge |
| CP2 | checkpoint | 192x192 | 378 | -158 | 448 | B7 | tower B deck |
| C1 |  | 96x48 | -14 | -158 | 352 | CP2 | tower A boom tip, 48 wide |
| C2 |  | 64x64 | -214 | -158 | 412 | C1 | collared ledge |
| C3 |  | 64x64 | -468 | -206 | 412 | C2 | ledge |
| C4 |  | 64x48 | -650 | -206 | 472 | C3 | collared pipe, 48 wide |
| C5 |  | 64x64 | -650 | 22 | 488 | C4 | jib ledge, +16 |
| GOAL | goal | 192x192 | -650 | 270 | 548 | C5, S | crane cab roof, end timer |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| S | A1 | cj | | | first-person | respawn S |  |  |  |
| A1 | A2 | jump | | | first-person | respawn S |  |  |  |
| A2 | A3 | cj | | | first-person | respawn S |  |  |  |
| A3 | A4 | cj | | | first-person | respawn S |  |  |  |
| A4 | A5 | jump | | | first-person | respawn S |  |  |  |
| A5 | CP1 | jump | | | first-person | respawn S |  |  |  |
| CP1 | B1 | jump | | | first-person | respawn CP1 |  |  |  |
| B1 | B2 | jump | | | first-person | respawn CP1 |  | 1.2 |  |
| B2 | B3 | jump | | | first-person | respawn CP1 |  | 1.2 |  |
| B3 | B4 | jump | | | first-person | respawn CP1 |  | 1.2 |  |
| B4 | B5 | jump | | | first-person | respawn CP1 |  |  |  |
| B5 | B6 | ladder | | |  |  |  |  |  |
| B6 | B7 | cj | | | first-person | respawn CP1 |  |  |  |
| B7 | CP2 | jump | | | first-person | respawn CP1 |  |  |  |
| CP2 | C1 | jump | | | first-person | respawn CP2 |  |  |  |
| C1 | C2 | cj | | | first-person | respawn CP2 |  |  |  |
| C2 | C3 | jump | | | first-person | respawn CP2 |  |  |  |
| C3 | C4 | cj | | | first-person | respawn CP2 |  |  |  |
| C4 | C5 | jump | | | first-person | respawn CP2 |  |  |  |
| C5 | GOAL | cj | | | first-person | respawn CP2 |  |  |  |
| CP1 | B2 | jump | | | first-person | respawn CP1 |  |  | optional expert line: skips the beam |
| A1 | B1 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A1 | B2 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A1 | B3 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A1 | B4 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A1 | B5 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A2 | B1 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A2 | B2 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A2 | B3 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A2 | B4 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A2 | B5 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A3 | B1 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A3 | B2 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A3 | B3 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A3 | B4 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A3 | B5 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A4 | B1 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A4 | B2 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A4 | B3 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A4 | B4 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A4 | B5 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A5 | B1 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A5 | B2 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A5 | B3 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A5 | B4 | blocked | | |  |  |  |  | debris netting on tower A's east face |
| A5 | B5 | blocked | | |  |  |  |  | debris netting on tower A's east face |
