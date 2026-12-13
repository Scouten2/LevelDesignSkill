## Kit

| Kit | Value |
|---|---|
| units | m |
| player_width | 0.8 |
| damage_fall | 5 |
| lethal_fall | 14 |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 3.5 | 1.0 | | | |
| mantle | 0.5 | | | 1.6 | |

## Nodes

| Node | Role | Landing | Visible from |
|---|---|---|---|
| CAR0 | start | 3.4x3.4 | |
| CARlo | | 3.4x3.4 | |
| CARhi | | 3.4x3.4 | |
| GAL | goal | 6.6x3.3 | CARlo, CARhi |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window |
|---|---|---|---|---|---|---|---|---|
| CAR0 | CARlo | ride | | | | | | |
| CAR0 | CARhi | ride | | | | | | |
| CARlo | GAL | jump | 0.3 | 0.7 | along | none | | 1.25 |
| CARhi | GAL | drop | 0.3 | -1.8 | along | none | | 1.25 |
| CARlo | GAL | mantle | 0.3 | 1.5 | along | none | | 1.25 |
