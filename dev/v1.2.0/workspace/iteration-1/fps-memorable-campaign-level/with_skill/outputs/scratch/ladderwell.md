# Ladderwell (spoke A base). Band line at Z = 25 m: below 1.0 g, above 0.5 g.
## Kit
| Kit | Value |
|---|---|
| units | m |
| player_width | 0.68 |
| player_height | 1.76 |
| damage_fall | 6 |
| lethal_fall | 15 |
| fall_from | apex |

## Moves
| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump1g | 5 | 2.4 | | | |
| jumphalf | 10 | 4.8 | | | |
| grapple | | | 25 | | |

## Nodes
| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| L0 | start | 12x12 | 0 | 0 | 0 | | Ladderwell floor, 1 g |
| L1 | | 6x12 | 0 | 12 | 12 | L0 | mezzanine via stairs, 1 g |
| L2 | rest | 6x6 | 13.25 | 12 | 25.2 | L1 | Line landing, first 0.5 g floor |
| L2b | | 4x6 | 18.25 | 12 | 28.2 | L2 | first 0.5 g jump-up, 3.0 m |
| NET | | 6x10 | 25.25 | 12 | 21 | L2b | safety net under the gauge gap (1 g) |
| L3 | | 6x6 | 30.75 | 12 | 28.2 | L2b | across the 7.5 m gauge gap |
| L4 | goal | 8x8 | 30.75 | 0 | 40 | L3 | freight lift platform |

## Links
| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| L0 | L1 | walk | | | first-person | none | both | | stairs |
| L1 | L2 | grapple | | | first-person | respawn L1 | | | anchor on Line landing lip |
| L2 | L2b | jumphalf | | | first-person | respawn L2 | both | | 3.0 m rise: impossible below the line (125%) |
| L2b | L3 | jumphalf | | | first-person | fall NET | | | 7.5 m gauge gap |
| NET | L2 | ladder | | | first-person | none | | | net ladder back to Line landing |
| L3 | L4 | grapple | | | first-person | respawn L3 | | | anchor under lift platform |
| L1 | L0 | blocked | | | | | | | mezz railing; stairs only |
| L1 | L2b | blocked | | | | | | | no grapple anchor (anchors only at L2 lip and under L4) |
| L2 | L3 | blocked | | | | | | | no anchor on L3 |
| L2 | L4 | blocked | | | | | | | lift platform anchor faces L3 only (shielded from L2 by the lift cage) |
| L2b | L4 | blocked | | | | | | | as above |
| NET | L2b | blocked | | | | | | | no anchor |
| NET | L3 | blocked | | | | | | | no anchor |
| NET | L4 | blocked | | | | | | | net sits under a 4 m deck overhang |
| L0 | L2b | blocked | | | | | | | no anchor |
| L1 | L3 | blocked | | | | | | | no anchor |
