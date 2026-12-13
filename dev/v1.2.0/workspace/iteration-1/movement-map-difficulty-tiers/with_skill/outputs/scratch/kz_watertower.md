# Easy kz_watertower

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
| S | start | 256x256 | -640 | -640 | 0 |  | start pad; tank visible overhead |
| A1 |  | 128x128 | -384 | -640 | 16 | S | crate |
| A2 |  | 128x128 | -160 | -608 | 32 | A1 | crate |
| A3 |  | 128x128 | 64 | -640 | 48 | A2 | crate |
| CP1 | checkpoint | 256x256 | 352 | -640 | 64 | A3 | pump house roof |
| B0 |  | 128x192 | 352 | -416 | 224 | CP1 | scaffold landing (ladder 1) |
| B1 |  | 128x128 | 352 | -160 | 224 | B0 | scaffold board |
| B2 |  | 128x128 | 320 | 72 | 240 | B1 | scaffold board |
| B3 |  | 128x128 | 352 | 280 | 264 | B2 | scaffold board, +24 step |
| CP2 | checkpoint | 256x256 | 352 | 568 | 264 | B3 | leg platform NE |
| C0 |  | 192x128 | 128 | 568 | 424 | CP2 | catwalk end (ladder 2) |
| C1 |  | 128x128 | -128 | 568 | 440 | C0 | pipe bracket |
| C2 |  | 128x128 | -360 | 600 | 440 | C1 | pipe bracket |
| C3 |  | 128x128 | -584 | 568 | 456 | C2 | pipe bracket |
| CP3 | checkpoint | 256x256 | -872 | 568 | 472 | C3 | leg platform NW |
| D1 |  | 128x128 | -872 | 280 | 488 | CP3 | gantry |
| D2 |  | 128x128 | -872 | 48 | 504 | D1 | gantry |
| RING | rest | 256x128 | -680 | 48 | 680 | D2 | tank ring walkway (ladder 3) |
| GOAL | goal | 256x256 | -424 | 48 | 744 | RING, S | tank roof, end timer (ladder 4) |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| S | A1 | jump | | | first-person | respawn S |  |  |  |
| A1 | A2 | jump | | | first-person | respawn S |  |  |  |
| A2 | A3 | jump | | | first-person | respawn S |  |  |  |
| A3 | CP1 | jump | | | first-person | respawn S |  |  |  |
| CP1 | B0 | ladder | | |  |  |  |  |  |
| B0 | B1 | jump | | | first-person | respawn CP1 |  |  |  |
| B1 | B2 | jump | | | first-person | respawn CP1 |  |  |  |
| B2 | B3 | jump | | | first-person | respawn CP1 |  |  |  |
| B3 | CP2 | jump | | | first-person | respawn CP1 |  |  |  |
| CP2 | C0 | ladder | | |  |  |  |  |  |
| C0 | C1 | jump | | | first-person | respawn CP2 |  |  |  |
| C1 | C2 | jump | | | first-person | respawn CP2 |  |  |  |
| C2 | C3 | jump | | | first-person | respawn CP2 |  |  |  |
| C3 | CP3 | jump | | | first-person | respawn CP2 |  |  |  |
| CP3 | D1 | jump | | | first-person | respawn CP3 |  |  |  |
| D1 | D2 | jump | | | first-person | respawn CP3 |  |  |  |
| D2 | RING | ladder | | |  |  |  |  |  |
| RING | GOAL | ladder | | |  |  |  |  |  |
