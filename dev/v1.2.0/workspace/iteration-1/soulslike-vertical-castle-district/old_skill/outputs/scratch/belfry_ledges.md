# Bell-ringer's Ledges (optional hidden detour)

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
| BF | start | | | | | | belfry floor (after mini-boss) |
| BW | | 2x1.5 | 0 | 0 | 18 | BF | broken louvre window, rope hanging out |
| RR | | 1.5x9 | 0 | 6 | 14.5 | BW | lead walkway along chapel roof ridge |
| CS | | 1.6x1.6 | 3.35 | 9.5 | 14.5 | RR, BW | chimney stack cap, capped flat |
| TB | goal, reward, secret | 2.5x3 | 8 | 9.5 | 14 | BW, MK, CS | tower balcony, corpse with glint |
| CG | rest | 10x8 | 4 | 6 | 12 | RR | cloister garden (catch area) |
| L2 | checkpoint | | | | | | Chapel Lantern |
| MK | rest | | | | | | market terrace |

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| BF | BW | walk | | | | | | | |
| BW | RR | drop | | | along | none | | | committed 3.5 m |
| RR | CS | jump | | | across | fall CG | | | |
| CS | TB | jump | | | across | fall CG | | | |
| TB | MK | walk | | | | | | | spiral stair, one-way door into market |
| CG | L2 | walk | | | | | | | gate into chapel terrace |
| L2 | BF | walk | | | | | | | belfry stairs (or hoist once open) |
| MK | L2 | walk | | | | | | | main route back up |
| RR | CG | drop | | | across | none | | | 2.5 m step-off into garden |
