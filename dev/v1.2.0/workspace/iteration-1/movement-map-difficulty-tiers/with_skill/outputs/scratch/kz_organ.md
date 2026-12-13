# Medium kz_organ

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
| S | start | 256x256 | 0 | 0 | 0 |  | start pad facing the organ |
| G1 |  | 96x128 | 272 | 0 | 32 | S | plain pipe +32 |
| G2 |  | 96x128 | 432 | 0 | 76 | G1 | plain pipe +44: plain jump still clears |
| G3 |  | 96x128 | 592 | 0 | 136 | G2 | brass collar: +60, crouch-jump only |
| CP1 | checkpoint | 256x256 | 864 | 0 | 136 | G3 | console bench |
| K1 |  | 128x96 | 864 | 320 | 136 | CP1 | manual key |
| K2 |  | 128x96 | 912 | 576 | 136 | K1 | manual key |
| K3 |  | 128x96 | 864 | 848 | 136 | K2 | manual key |
| K4 |  | 128x96 | 864 | 1094 | 152 | K3 | manual key, +16 |
| CP2 | checkpoint | 256x256 | 864 | 1390 | 152 | K4 | music desk |
| P1 |  | 96x96 | 864 | 1662 | 212 | CP2 | collared pipe |
| P2 |  | 96x96 | 896 | 1908 | 244 | P1 | plain pipe +32 |
| P3 |  | 96x96 | 896 | 2116 | 304 | P2 | collared pipe |
| P4 |  | 96x96 | 864 | 2372 | 304 | P3 | pipe |
| CP3 | checkpoint | 192x256 | 864 | 2644 | 304 | P4 | pipe shade |
| L1 |  | 128x256 | 704 | 2644 | 496 | CP3 | swell box roof (ladder up the case) |
| W1 |  | 128x128 | 366 | 2644 | 432 | L1 | downward leap onto the tower pipes |
| W2 |  | 96x128 | 366 | 2332 | 432 | W1 | pipe |
| W3 |  | 96x96 | 366 | 2100 | 492 | W2 | collared pipe |
| GOAL | goal | 256x256 | 366 | 1740 | 492 | W3, S | great pipe top, end timer |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| S | G1 | jump | | | first-person | respawn S |  |  |  |
| G1 | G2 | jump | | | first-person | respawn S |  |  |  |
| G2 | G3 | cj | | | first-person | respawn S |  |  |  |
| G3 | CP1 | jump | | | first-person | respawn S |  |  |  |
| CP1 | K1 | jump | | | first-person | respawn CP1 |  |  |  |
| K1 | K2 | jump | | | first-person | respawn CP1 |  |  |  |
| K2 | K3 | jump | | | first-person | respawn CP1 |  |  |  |
| K3 | K4 | jump | | | first-person | respawn CP1 |  |  |  |
| K4 | CP2 | jump | | | first-person | respawn CP1 |  |  |  |
| CP2 | P1 | cj | | | first-person | respawn CP2 |  |  |  |
| P1 | P2 | jump | | | first-person | respawn CP2 |  |  |  |
| P2 | P3 | cj | | | first-person | respawn CP2 |  |  |  |
| P3 | P4 | jump | | | first-person | respawn CP2 |  |  |  |
| P4 | CP3 | jump | | | first-person | respawn CP2 |  |  |  |
| CP3 | L1 | ladder | | |  |  |  |  |  |
| L1 | W1 | jump | | | first-person | respawn CP3 |  |  |  |
| W1 | W2 | jump | | | first-person | respawn CP3 |  |  |  |
| W2 | W3 | cj | | | first-person | respawn CP3 |  |  |  |
| W3 | GOAL | jump | | | first-person | respawn CP3 |  |  |  |
| L1 | W2 | jump | | | first-person | respawn CP3 |  |  | optional shortcut: skips W1 |
