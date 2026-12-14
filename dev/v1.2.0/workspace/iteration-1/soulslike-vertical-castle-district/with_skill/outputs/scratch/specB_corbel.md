## Kit

| Kit | Value |
|---|---|
| units | m |
| player_width | 0.84 |
| player_height | 1.8 |
| damage_fall | 8 |
| lethal_fall | 15 |
| fall_from | apex |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 3.0 | 0.9 | | | |
| sprint_jump | 4.2 | 1.0 | | | |

## Nodes

| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| SPN | start | 3x2.5 | 60 | 32.5 | 9.5 | | spine, north edge; broken corbel bracket = take-off cue |
| CB1 | | 3x1.2 | 60 | 34.35 | 6.0 | SPN | corbel ledge start, 3.5 m below spine top |
| CB2 | | 3x1.2 | 75 | 34.35 | 9.0 | CB1 | corbel end, rises with the tower |
| DB | | 3x2 | 75 | 38.5 | 8.0 | CB2, MT | chandler's dormer balcony, corpse with glint |
| AT | goal, reward, secret | 6x5 | 75 | 42 | 8.0 | DB | chandler's attic |
| SH | | 4x1.5 | 75 | 36.5 | 5.5 | CB2 | shed roof under the gap (catch) |
| ST | | 6x6 | 75 | 46 | 0 | AT | street; walk back to Bell Market |
| SPE | | 2x7.5 | 69 | 30 | 11.3 | SPN | spine end before the collapse |
| MT | | 20x20 | 40 | 70 | 6 | | Market Terraces vantage |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| SPN | SPE | walk | | | | | both | | |
| SPN | CB1 | drop | | | | | | | committed drop onto corbel |
| CB1 | CB2 | walk | | | | | both | | 1.2 m ledge, walked |
| CB2 | DB | jump | | | across | fall SH | | | |
| DB | AT | walk | | | | | both | | |
| AT | ST | walk | | | | | | | attic stair, door barred from street side |
| SH | ST | drop | | | | | | | |
| ST | SPN | walk | | | | | | | street -> Bell Market -> crown ramp, ~40 s |
| MT | SPN | walk | | | | | | | via stairs and Bell Market |
| SPE | CB2 | drop | | | | | | | intended: the corbel runs under the whole north edge, any step-off lands on it |
| SPE | CB1 | drop | | | | | | | same ledge, further back |
| SPE | DB | sprint_jump | | | across | fall SH | | | intended expert skip (79%): straight off the spine to the balcony |
| CB2 | AT | blocked | | | | | | | attic wall; entry only through the dormer |
| SPE | AT | blocked | | | | | | | attic roof and wall |
