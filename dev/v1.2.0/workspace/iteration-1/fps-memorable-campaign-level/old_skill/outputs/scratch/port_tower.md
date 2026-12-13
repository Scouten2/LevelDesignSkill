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
| L0 | start | 1000x1000 | 5500 | -3000 | 0 | | under-lane exit, port dock floor F0 |
| L2 | rest | 2000x1500 | 8250 | -3000 | 600 | L0 | tower F1 deck |
| L5 | | 1000x800 | 9400 | -3000 | 300 | L2 | catch ledge under the plate, ladder back to L2 |
| L3 | | 400x600 | 9750 | -3000 | 700 | L2 | hanging hull plate |
| H0 | start | 600x400 | 4500 | -1100 | 1200 | | Calibration Walk port end F2 |
| H1 | | 3000x300 | 6500 | -2000 | 1200 | H0 | F2 gantry, ends at X 8000 |
| L4 | goal | 1200x1200 | 10700 | -3000 | 1200 | L3,H1 | F2 vantage over Plate Yard |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| L0 | L2 | grapple | | | first-person | none | | | grapple #1, anchor on F1 lip |
| L2 | L3 | double_jump | | | first-person | fall L5 | | | |
| L5 | L2 | ladder | | | first-person | none | | | |
| L3 | L4 | grapple | | | first-person | none | | | grapple #2, anchor on F2 lip faces the plate |
| H0 | H1 | walk | | | first-person | none | | | |
| H1 | L4 | grapple | | | first-person | none | | | |
| L2 | L4 | blocked | | | | | | | F2 deck overhang; anchor faces the plate side only |
| L5 | L4 | blocked | | | | | | | under the plate, no anchor in view |
| L5 | L3 | blocked | | | | | | | plate underside smooth, no anchor |
