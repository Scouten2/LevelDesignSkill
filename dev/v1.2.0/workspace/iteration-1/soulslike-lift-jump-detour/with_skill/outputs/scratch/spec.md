# Counterweight detour spec (Unity, metres, Y up)

Sequence: Counterweight detour   Type: detour
Think+Do (light Think: realise the weight moves; easy Do: one timed step-off)
Reward: rare upgrade material + unique item   Discovery: grate at lift base shows lit cellar; counterweight passes every ride; lantern-lit gallery gap at 20 m
Camera: free (hinted during the weight ride)   Failure model: A (a mistimed step-off just rides on)
Target tier: 2   Target retries: 0-2 step-off attempts

## Kit

| Kit | Value |
|---|---|
| units | m |
| player_width | 0.8 |
| player_height | 1.8 |
| damage_fall | 5 |
| lethal_fall | 14 |
| fall_from | apex |

## Moves

| Move | Distance | Height | Range | Rise | Gate |
|---|---|---|---|---|---|
| jump | 3.5 | 1.0 | | | |
| mantle | 0.5 | | | 1.6 | |

## Nodes

| Node | Role | Landing | X | Y | Z | Visible from | Note |
|---|---|---|---|---|---|---|---|
| LB | start, checkpoint | 12x6 | 5 | 0 | -3 | | lower landing, grace site, iron grate over the cellar |
| CARG | | 3.4x3.4 | 2 | 19.5 | 2 | LB | lift car at the moment its floor is 0.5 m below the gallery (rising, 2 m/s) |
| GAL | | 7x4 | 3.5 | 20 | 6 | CARG | brakeman's gallery behind a 3.0 x 3.8 m gap in the shaft's north wall; lantern; send-lever |
| CWG | | 2x2 | 5.75 | 20 | 2.75 | GAL, CARG | counterweight top, flush with the gallery (only while the car is parked at the bottom) |
| CWC | | 2x2 | 5.75 | -10 | 2.75 | | counterweight top at its lowest, flush with the cellar |
| CEL | goal, reward, secret | 6x7.5 | 7.5 | -10 | -2.25 | LB, CWC | cistern cellar under the lower landing; reward under the grate |
| TOP | rest | 6x6 | 2 | 30 | 7 | | main path continues: top landing |

## Links

| From | To | Move | Gap | Rise | Camera | Fail | Dir | Window | Note |
|---|---|---|---|---|---|---|---|---|---|
| LB | CARG | ride | | | | | | | main lift, 15 s full ride |
| CARG | TOP | ride | | | | | | | main path |
| TOP | LB | ride | | | | | | | call lever at each end |
| CARG | GAL | jump | 0.3 | 0.5 | along | none | | 1.25 | step-off; car-to-wall gap 0.3 m < player width, so a mistimed try just rides on |
| GAL | CARG | drop | | | along | none | | 1.25 | optional: step back onto the car as it passes (gallery lever sends it) |
| GAL | CWG | walk | | | | | | | after pulling the send-lever: car goes down, weight comes up, interlock gate opens |
| CWG | CWC | ride | | | | | both | | counterweight, 30 m down at 2 m/s, chain-pull on the weight |
| CWC | CEL | walk | | | | | both | | interlock gate on the cellar side |
| CEL | LB | walk | | | | | | | 10 m spiral stair to a trapdoor beside the grace; barred from below (one-way until opened) |
| CARG | CWG | blocked | | | | | | | iron grille between car shaft and weight well |
| CARG | CWC | blocked | | | | | | | grille |
| LB | CEL | blocked | | | | | | | floor grate |
| GAL | CWC | blocked | | | | | | | interlock gate closed unless the weight is flush |
| CWG | CEL | blocked | | | | | | | well walls |
| LB | CWC | blocked | | | | | | | floor grate over the cellar |
| CARG | CEL | blocked | | | | | | | shaft walls and the car pit floor |
| GAL | CEL | blocked | | | | | | | gallery floor and well walls |
| TOP | CARG | blocked | | | | | | | top landing's interlock gate: opens only when the car is flush |
| TOP | GAL | blocked | | | | | | | top landing floor is the gallery's ceiling |
| TOP | CWG | blocked | | | | | | | well is roofed by the pulley housing |
| TOP | CWC | blocked | | | | | | | well is roofed by the pulley housing |
| TOP | CEL | blocked | | | | | | | solid masonry |
