# The Fall, half band (0.5 g): line gantry 125 -> Half Deck B
## Kit
| Kit | Value |
|---|---|
| units | m |
| player_width | 0.68 |
| damage_fall | 12 |
| lethal_fall | 30 |
| fall_from | apex |

## Moves
| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jumph | 10 | 4.8 | | | |
| grapple | | | 25 | | |

## Nodes
| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| G2 | start | 30x30 | 0 | 0 | 125 | | Line gantry 125 |
| G3 | | 6x8 | 19 | 0 | 115 | G2 | burning crane boom |
| G4 | | 6x8 | 19 | 14 | 106 | G3 | cradle counter-rail |
| X | | 4x4 | 30 | 14 | 106 | G4 | girder stub across a 5 m gap |
| HB | goal,checkpoint | 30x20 | 30 | 30 | 100 | G4,X | Half Deck B; CP6 |

## Links
| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| G2 | G3 | drop | | | first-person | none | | | 10 m |
| G3 | G4 | drop | | | first-person | none | | | 9 m |
| G4 | X | jumph | | | first-person | respawn G4 | | | 6 m gap over the burning hole |
| X | HB | drop | | | first-person | none | | | 6 m |
| G4 | HB | grapple | | | first-person | respawn G4 | | | anchor on HB railing: the alternative to the jump |
| G2 | G4 | blocked | | | | | | | G3 boom overhangs |
| G2 | HB | blocked | | | | | | | gantry deck |
| G3 | X | blocked | | | | | | | boom shields |
| G3 | HB | blocked | | | | | | | boom shields |
| G2 | X | blocked | | | | | | | gantry deck |
