### kz_watertower
| # | Jump | Move | Gap | Rise | % of move | Landing (size; X, Y, Z) | Notes |
|---|---|---|---|---|---|---|---|
| 0 | start S | | | | | 256x256; -640, -640, 0 | start pad; tank visible overhead |
| 1 | S → A1 | jump | 64 | +16 | 29% | 128x128; -384, -640, 16 | crate |
| 2 | A1 → A2 | jump | 96 | +16 | 43% | 128x128; -160, -608, 32 | crate |
| 3 | A2 → A3 | jump | 96 | +16 | 43% | 128x128; 64, -640, 48 | crate |
| 4 | A3 → CP1 (checkpoint) | jump | 96 | +16 | 43% | 256x256; 352, -640, 64 | pump house roof |
| 5 | CP1 → B0 | ladder | 0 | +160 | - | 128x192; 352, -416, 224 | scaffold landing (ladder 1) |
| 6 | B0 → B1 | jump | 96 | +0 | 40% | 128x128; 352, -160, 224 | scaffold board |
| 7 | B1 → B2 | jump | 104 | +16 | 47% | 128x128; 320, 72, 240 | scaffold board |
| 8 | B2 → B3 | jump | 80 | +24 | 43% | 128x128; 352, 280, 264 | scaffold board, +24 step |
| 9 | B3 → CP2 (checkpoint) | jump | 96 | +0 | 40% | 256x256; 352, 568, 264 | leg platform NE |
| 10 | CP2 → C0 | ladder | 0 | +160 | - | 192x128; 128, 568, 424 | catwalk end (ladder 2) |
| 11 | C0 → C1 | jump | 96 | +16 | 43% | 128x128; -128, 568, 440 | pipe bracket |
| 12 | C1 → C2 | jump | 104 | +0 | 43% | 128x128; -360, 600, 440 | pipe bracket |
| 13 | C2 → C3 | jump | 96 | +16 | 43% | 128x128; -584, 568, 456 | pipe bracket |
| 14 | C3 → CP3 (checkpoint) | jump | 96 | +16 | 43% | 256x256; -872, 568, 472 | leg platform NW |
| 15 | CP3 → D1 | jump | 96 | +16 | 43% | 128x128; -872, 280, 488 | gantry |
| 16 | D1 → D2 | jump | 104 | +16 | 47% | 128x128; -872, 48, 504 | gantry |
| 17 | D2 → RING (rest) | ladder | 0 | +176 | - | 256x128; -680, 48, 680 | tank ring walkway (ladder 3) |
| 18 | RING → GOAL (goal) | ladder | 0 | +64 | - | 256x256; -424, 48, 744 | tank roof, end timer (ladder 4) |

### kz_organ
| # | Jump | Move | Gap | Rise | % of move | Landing (size; X, Y, Z) | Notes |
|---|---|---|---|---|---|---|---|
| 0 | start S | | | | | 256x256; 0, 0, 0 | start pad facing the organ |
| 1 | S → G1 | jump | 96 | +32 | 57% | 96x128; 272, 0, 32 | plain pipe +32 |
| 2 | G1 → G2 | jump | 64 | +44 | 79% | 96x128; 432, 0, 76 | plain pipe +44: plain jump still clears |
| 3 | G2 → G3 | cj | 64 | +60 | 42% | 96x128; 592, 0, 136 | brass collar: +60, crouch-jump only |
| 4 | G3 → CP1 (checkpoint) | jump | 96 | +0 | 40% | 256x256; 864, 0, 136 | console bench |
| 5 | CP1 → K1 | jump | 144 | +0 | 60% | 128x96; 864, 320, 136 | manual key |
| 6 | K1 → K2 | jump | 160 | +0 | 67% | 128x96; 912, 576, 136 | manual key |
| 7 | K2 → K3 | jump | 176 | +0 | 73% | 128x96; 864, 848, 136 | manual key |
| 8 | K3 → K4 | jump | 150 | +16 | 68% | 128x96; 864, 1094, 152 | manual key, +16 |
| 9 | K4 → CP2 (checkpoint) | jump | 120 | +0 | 50% | 256x256; 864, 1390, 152 | music desk |
| 10 | CP2 → P1 | cj | 96 | +60 | 63% | 96x96; 864, 1662, 212 | collared pipe |
| 11 | P1 → P2 | jump | 150 | +32 | 76% | 96x96; 896, 1908, 244 | plain pipe +32 |
| 12 | P2 → P3 | cj | 112 | +60 | 73% | 96x96; 896, 2116, 304 | collared pipe |
| 13 | P3 → P4 | jump | 160 | +0 | 67% | 96x96; 864, 2372, 304 | pipe |
| 14 | P4 → CP3 (checkpoint) | jump | 96 | +0 | 40% | 192x256; 864, 2644, 304 | pipe shade |
| 15 | CP3 → L1 | ladder | 0 | +192 | - | 128x256; 704, 2644, 496 | swell box roof (ladder up the case) |
| 16 | L1 → W1 | jump | 210 | -64 | 71% | 128x128; 366, 2644, 432 | downward leap onto the tower pipes |
| 17 | W1 → W2 | jump | 184 | +0 | 77% | 96x128; 366, 2332, 432 | pipe |
| 18 | W2 → W3 | cj | 120 | +60 | 78% | 96x96; 366, 2100, 492 | collared pipe |
| 19 | W3 → GOAL (goal) | jump | 184 | +0 | 77% | 256x256; 366, 1740, 492 | great pipe top, end timer |
| 20 | L1 → W2 | jump | 256 | -64 | 87% | 96x128; 366, 2332, 432 | optional shortcut: skips W1 |

### kz_twin_cranes
| # | Jump | Move | Gap | Rise | % of move | Landing (size; X, Y, Z) | Notes |
|---|---|---|---|---|---|---|---|
| 0 | start S | | | | | 256x256; 0, 0, 0 | start pad at the foot of tower A |
| 1 | S → A1 | cj | 116 | +60 | 76% | 64x64; 0, 276, 60 | scaffold ledge |
| 2 | A1 → A2 | jump | 188 | +0 | 78% | 64x64; 48, 528, 60 | scaffold ledge |
| 3 | A2 → A3 | cj | 118 | +60 | 77% | 64x64; 48, 710, 120 | scaffold ledge |
| 4 | A3 → A4 | cj | 120 | +60 | 78% | 64x64; 0, 894, 180 | scaffold ledge |
| 5 | A4 → A5 | jump | 190 | +0 | 79% | 48x64; 0, 1148, 180 | pipe end, 48 wide |
| 6 | A5 → CP1 (checkpoint) | jump | 120 | +32 | 60% | 192x192; 0, 1396, 212 | tower A deck |
| 7 | CP1 → B1 | jump | 250 | -96 | 79% | 64x96; 378, 1396, 116 | tower B beam, 96 lower |
| 8 | B1 → B2 | jump | 188 | +0 | 78% | 64x64; 378, 1128, 116 | sinking board; 1.2 s window |
| 9 | B2 → B3 | jump | 190 | +0 | 79% | 64x64; 410, 874, 116 | sinking board; 1.2 s window |
| 10 | B3 → B4 | jump | 172 | +16 | 78% | 64x64; 378, 638, 132 | sinking board; 1.2 s window |
| 11 | B4 → B5 | jump | 100 | +0 | 42% | 128x128; 378, 442, 132 | ladder foot |
| 12 | B5 → B6 | ladder | 0 | +256 | - | 128x96; 378, 330, 388 | top of ladder |
| 13 | B6 → B7 | cj | 120 | +60 | 78% | 64x64; 378, 130, 448 | collared ledge |
| 14 | B7 → CP2 (checkpoint) | jump | 160 | +0 | 67% | 192x192; 378, -158, 448 | tower B deck |
| 15 | CP2 → C1 | jump | 248 | -96 | 78% | 96x48; -14, -158, 352 | tower A boom tip, 48 wide |
| 16 | C1 → C2 | cj | 120 | +60 | 78% | 64x64; -214, -158, 412 | collared ledge |
| 17 | C2 → C3 | jump | 190 | +0 | 79% | 64x64; -468, -206, 412 | ledge |
| 18 | C3 → C4 | cj | 118 | +60 | 77% | 64x48; -650, -206, 472 | collared pipe, 48 wide |
| 19 | C4 → C5 | jump | 172 | +16 | 78% | 64x64; -650, 22, 488 | jib ledge, +16 |
| 20 | C5 → GOAL (goal) | cj | 120 | +60 | 78% | 192x192; -650, 270, 548 | crane cab roof, end timer |
| 21 | CP1 → B2 | jump | 287 | -96 | 90% | 64x64; 378, 1128, 116 | optional expert line: skips the beam |

