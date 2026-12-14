A climb where the goal tower is higher than a jump and far away: it must not read as a
"looks makeable" skip from the start.

| Kit | Value |
|---|---|
| units | u |
| player_width | 32 |

| Move | Distance | Height |
|---|---|---|
| jump | 240 | 56 |

| Node | Role | Landing | X | Y | Z |
|---|---|---|---|---|---|
| S | start | 128x128 | 0 | 0 | 0 |
| A | | 128x128 | 300 | 0 | 30 |
| B | | 128x128 | 600 | 0 | 60 |
| C | | 128x128 | 900 | 0 | 65 |
| G | goal | 128x128 | 1200 | 0 | 65 |

| From | To | Move | Gap | Rise | Fail |
|---|---|---|---|---|---|
| S | A | jump | 172 | 30 | respawn |
| A | B | jump | 172 | 30 | respawn |
| B | C | jump | 172 | 5 | respawn |
| C | G | jump | 172 | 0 | respawn |
