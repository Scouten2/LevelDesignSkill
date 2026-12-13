## Kit

| Kit | Value |
|---|---|
| units | m |
| player_width | 0.8 |
| damage_fall | 5 |
| lethal_fall | 14 |
| fall_from | apex |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 3.5 | 1.0 | | | |
| jump_short | 2.4 | 0.8 | | | |
| mantle | 0.4 | | | 1.6 | |
| jump_mantle | 1.75 | | | 2.6 | |

## Nodes

| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| LB | start, checkpoint | 3x3 | 0 | 0 | 0 | | lift bottom |
| LT | rest | 3x3 | 0 | 30 | 0 | | lift top |
| LC | | 3x3 | 0 | 17.4 | 0 | | car at step-off |
| SL | | 3.2x2 | 3.4 | 17 | 0 | LC | broken balcony |
| P1 | | 4x2.4 | 9 | 16.4 | 0 | SL, LC | pier 1 |
| P2 | | 4x2.4 | 15.4 | 16.4 | 0 | P1, SL | pier 2 |
| LF | goal, reward, secret | 4x4 | 19.4 | 17.6 | 0 | LC, SL, P1, P2 | loft |
| TF | | 4x4 | 19.4 | 13.6 | 0 | LF | tower floor |
| TB | | 4x4 | 19.4 | 0 | 0 | | tower base |
| RF | rest | 13x12 | 10.5 | 7 | 0 | | chapel roof |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| LB | LT | ride | | | | | both | | lift |
| LB | LC | ride | | | | | | | |
| LT | LC | ride | | | | | | | |
| LC | LB | ride | | | | | | | |
| LC | LT | ride | | | | | | | |
| LC | SL | jump | | | along | none | | 1.6 | step-off |
| SL | P1 | jump_short | | | along | fall RF | | | |
| P1 | P2 | jump | | | along | fall RF | | | |
| P2 | LF | mantle | | | along | fall RF | | | |
| LF | TF | drop | | | | | | | |
| TF | TB | walk | | | | | | | spiral stair |
| TB | LB | walk | | | | | | | barred door, opens from inside |
| RF | LB | ladder | | | | | | | kick-down ladder |
| LT | SL | blocked | | | | | | | shaft: SL sits in the wall recess, not under the top landing |
| LT | P1 | blocked | | | | | | | shaft walls |
| TF | P2 | blocked | | | | | | | tower wall; P2 is outside |
