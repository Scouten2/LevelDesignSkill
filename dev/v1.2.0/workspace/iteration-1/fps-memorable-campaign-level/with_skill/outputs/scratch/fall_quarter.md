# The Fall, quarter band (0.25 g), spoke B: collar lip -> line gantry 125
## Kit
| Kit | Value |
|---|---|
| units | m |
| player_width | 0.68 |
| damage_fall | 24 |
| lethal_fall | 60 |
| fall_from | apex |

## Moves
| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jumpq | 20 | 9.6 | | | |
| grapple | | | 25 | | |

## Nodes
| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| CL | start | 8x30 | -11 | 0 | 170 | | collar B lip, first floor below the 0 g line (175) |
| SH | | 5x8 | 2 | 0 | 160 | CL | plate wedged in shaft by the falling core |
| Q | checkpoint | 12x30 | 15 | 0 | 150 | CL,SH | Quarter Deck B, rim of the core's hole; CP5 |
| G1 | | 6x10 | 2 | 8 | 138 | Q | torn truss gantry |
| G2 | goal | 30x30 | 0 | 0 | 125 | G1,Q | Line gantry 125 (band line painted on it) |

## Links
| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| CL | SH | drop | | | first-person | none | | | 10 m committed |
| SH | Q | drop | | | first-person | none | | | 10 m |
| CL | Q | drop | | | first-person | none | | | direct 20 m drop: 83% of damage, committed |
| Q | G1 | drop | | | first-person | none | | | 12 m |
| G1 | G2 | drop | | | first-person | none | | | 13 m |
| Q | G2 | blocked | | | | | | | G1 overhangs G2 under Q; expert hole-drop handled separately (hand-computed) |
| CL | G1 | blocked | | | | | | | Quarter deck floor in between |
| SH | G1 | blocked | | | | | | | deck floor in between |
| SH | G2 | blocked | | | | | | | deck floor in between |
| CL | G2 | blocked | | | | | | | deck floor in between |
