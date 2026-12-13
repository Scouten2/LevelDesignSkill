# Buttress Descent (critical path twist)

| Kit | Value |
|---|---|
| units | m |
| player_width | 0.84 |
| player_height | 1.8 |
| damage_fall | 8 |
| lethal_fall | 15 |
| fall_from | apex |

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 3.2 | 0.8 | | | |

| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| RB | start | 4x4 | 0 | 0 | 18 | | rampart end at the raised bridge |
| BU | | 3x6 | 0 | 5.5 | 13.5 | RB | buttress roof, corpse with item |
| AP | | 2x3 | -3 | 4 | 8 | RB | drain apron, costly drop target |
| SF | | 4x3 | 0 | 10 | 8 | BU | scaffold platform |
| DM | goal, checkpoint | 3x3 | 3.5 | 10 | 8 | SF | drain mouth, Lantern 3 |

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| RB | BU | drop | | | along | none | | | committed 4.5 m |
| BU | SF | drop | | | along | none | | | committed 5.5 m |
| RB | AP | drop | | | along | none | | | costly 10 m, optional fast route |
| AP | SF | walk | | | | | | | catwalk |
| SF | DM | walk | | | | | | | plank into drain |
| BU | DM | drop | | | along | none | | | committed 5.5 m straight onto the drain lip (same as via SF) |
| RB | SF | blocked | | | | | | | 1.3 m parapet with merlons; only the broken railing over BU and the gap over AP open |
| RB | DM | blocked | | | | | | | same parapet |
