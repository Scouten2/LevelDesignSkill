## Kit

| Kit | Value |
|---|---|
| units | cm |
| player_width | 84 |
| damage_fall | 800 |
| lethal_fall | 2000 |
| fall_from | apex |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 280 | 120 | | | |
| double_jump | 500 | 200 | | | |
| grapple | | | 2500 | | |

## Nodes

| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| S1 | start | 1000x1000 | 17000 | 3200 | 600 | | starboard tower F1 deck, under the lane |
| B1 | | 3000x400 | 18500 | 4300 | 600 | S1 | F1 bridge to the bow scaffold |
| M0 | | 500x600 | 21550 | 4300 | 600 | B1 | muzzle maintenance arm end |
| M1 |  | 400x400 | 22000 | 0 | 1300 | M0 | muzzle lip, ship at AIM-C (home) |
| G0 | goal | 1000x1000 | 17000 | 3200 | 0 | | floor below; placeholder goal for this state |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| S1 | B1 | walk | | | first-person | none | both | | |
| B1 | M0 | walk | | | first-person | none | both | | |
| M0 | M1 | teaser | | | first-person | none | | | muzzle out of range at AIM-C
| S1 | G0 | drop | | | first-person | none | | | |
