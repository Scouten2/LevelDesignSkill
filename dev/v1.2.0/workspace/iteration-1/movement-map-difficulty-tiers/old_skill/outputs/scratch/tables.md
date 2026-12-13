===== t1 pass 1 []
| Block | Top size | X | Y | Z | Role / note |
|---|---|---|---|---|---|
| S | 256x256 | 0 | 0 | 64 | start, checkpoint, start pad |
| A1 | 128x128 | 256 | 0 | 64 |  |
| A2 | 128x128 | 480 | 0 | 80 |  |
| CP1 | 192x192 | 720 | 0 | 104 | checkpoint, doorway pad |
| A4 | 128x128 | 720 | 272 | 104 |  |
| A5 | 128x128 | 720 | 496 | 128 |  |
| A6 | 128x128 | 720 | 688 | 96 |  |
| CP2 | 192x192 | 720 | 948 | 96 | checkpoint, doorway pad |
| BAL | 192x128 | 528 | 948 | 192 | rest, ladder top |
| A8 | 128x128 | 248 | 948 | 192 |  |
| END | 256x256 | -24 | 948 | 208 | goal, end pad + timer |

| # | Jump | Move | Gap | Rise | Use | Miss → | Note |
|---|---|---|---|---|---|---|---|
| 1 | S → A1 | jump | 64 | +0 | 27% | tp S |  |
| 2 | A1 → A2 | jump | 96 | +16 | 43% | tp S |  |
| 3 | A2 → CP1 | jump | 80 | +24 | 43% | tp S |  |
| 4 | CP1 → A4 | jump | 112 | +0 | 47% | tp CP1 |  |
| 5 | A4 → A5 | jump | 96 | +24 | 46% | tp CP1 |  |
| 6 | A5 → A6 | jump | 64 | -32 | 24% | tp CP1 |  |
| 7 | A6 → CP2 | jump | 100 | +0 | 42% | tp CP1 |  |
| 8 | CP2 → BAL | ladder | 0 | +96 | - | - |  |
| 9 | BAL → A8 | jump | 120 | +0 | 50% | tp CP2 |  |
| 10 | A8 → END | jump | 80 | +16 | 36% | tp CP2 |  |

===== t3 pass 3 [{'check': 'depth-axis', 'status': 'WARN', 'details': ['first person: 2 jumps above 75% and 0 landings under 3 x player width along the jump; give tops countable grid textures, edge stripes and a landing marker or shadow']}]
| Block | Top size | X | Y | Z | Role / note |
|---|---|---|---|---|---|
| S | 256x256 | 0 | 0 | 64 | start, checkpoint, start pad |
| B1 | 128x128 | 240 | 0 | 104 | step 1: plain jump works |
| B2 | 128x128 | 400 | 0 | 166 | step 2: 62u rise, yellow pipe band = crouch-jump |
| CP1 | 192x192 | 624 | 0 | 226 | checkpoint, step 3 / doorway, ladder base |
| L1 | 128x128 | 624 | 160 | 418 | rest, ladder top |
| B4 | 128x128 | 624 | 448 | 418 |  |
| B5 | 128x128 | 624 | 752 | 386 |  |
| B6 | 128x128 | 624 | 928 | 446 | pipe band |
| CP2 | 192x192 | 624 | 1272 | 446 | checkpoint, doorway pad |
| C1 | 128x128 | 912 | 1272 | 446 | crumbles 2 s after touch |
| C2 | 128x128 | 1184 | 1272 | 462 | crumbles 2 s after touch |
| B8 | 128x128 | 1472 | 1272 | 462 | ladder base |
| B9 | 128x128 | 1600 | 1272 | 718 | rest, ladder top |
| B10 | 128x128 | 1920 | 1272 | 718 |  |
| END | 256x256 | 2152 | 1272 | 780 | goal, pipe band; end pad |

| # | Jump | Move | Gap | Rise | Use | Miss → | Note |
|---|---|---|---|---|---|---|---|
| 1 | S → B1 | jump | 48 | +40 | 71% | tp S |  |
| 2 | B1 → B2 | crouchjump | 32 | +62 | 22% | tp S |  |
| 3 | B2 → CP1 | crouchjump | 64 | +60 | 42% | tp S |  |
| 4 | CP1 → L1 | ladder | 0 | +192 | - | - |  |
| 5 | L1 → B4 | jump | 160 | +0 | 67% | tp CP1 |  |
| 6 | B4 → B5 | jump | 176 | -32 | 65% | tp CP1 |  |
| 7 | B5 → B6 | crouchjump | 48 | +60 | 31% | tp CP1 |  |
| 8 | B6 → CP2 | jump | 184 | +0 | 77% | tp CP1 |  |
| 9 | CP2 → C1 | jump | 128 | +0 | 53% | tp CP2 |  |
| 10 | C1 → C2 | jump | 144 | +16 | 65% | tp CP2 | leave within 2s (block crumbles) |
| 11 | C2 → B8 | jump | 160 | +0 | 67% | tp CP2 | leave within 2s (block crumbles) |
| 12 | B8 → B9 | ladder | 0 | +256 | - | - |  |
| 13 | B9 → B10 | jump | 192 | +0 | 80% | tp CP2 |  |
| 14 | B10 → END | crouchjump | 40 | +62 | 27% | tp CP2 |  |

===== t5 pass 5 [{'check': 'depth-axis', 'status': 'WARN', 'details': ['first person: 9 jumps above 75% and 2 landings under 3 x player width along the jump; give tops countable grid textures, edge stripes and a landing marker or shadow']}]
| Block | Top size | X | Y | Z | Role / note |
|---|---|---|---|---|---|
| S | 256x256 | 0 | 0 | 64 | start, checkpoint, start pad |
| H1 | 96x96 | 376 | 0 | 64 |  |
| H2 | 96x96 | 648 | 0 | 96 |  |
| H3 | 96x96 | 808 | 0 | 156 | pipe band |
| H4 | 64x96 | 1104 | 0 | 156 |  |
| CP1 | 192x192 | 1440 | 0 | 108 | checkpoint, doorway pad, ladder base |
| L2 | 128x128 | 1440 | 160 | 332 | ladder top ledge |
| K1 | 96x96 | 1440 | 464 | 332 | crumbles 0.8 s after touch |
| K2 | 96x96 | 1440 | 744 | 348 | crumbles 0.8 s after touch |
| K3 | 96x96 | 1440 | 1040 | 316 |  |
| K4 | 96x96 | 1440 | 1184 | 376 | pipe band |
| CP2 | 192x192 | 1440 | 1536 | 376 | checkpoint, doorway pad |
| F1 | 96x64 | 1800 | 1536 | 376 | crumbles 0.8 s after touch |
| F2 | 96x64 | 2072 | 1536 | 408 | crumbles 0.8 s after touch |
| F3 | 96x96 | 2264 | 1536 | 468 | pipe band |
| F4 | 64x64 | 2544 | 1536 | 468 |  |
| END | 256x256 | 2872 | 1536 | 420 | goal, end pad |

| # | Jump | Move | Gap | Rise | Use | Miss → | Note |
|---|---|---|---|---|---|---|---|
| 1 | S → H1 | jump | 200 | +0 | 83% | tp S |  |
| 2 | H1 → H2 | jump | 176 | +32 | 89% | tp S |  |
| 3 | H2 → H3 | crouchjump | 64 | +60 | 42% | tp S |  |
| 4 | H3 → H4 | jump | 216 | +0 | 90% | tp S |  |
| 5 | H4 → CP1 | jump | 208 | -48 | 73% | tp S |  |
| 6 | CP1 → L2 | ladder | 0 | +224 | - | - |  |
| 7 | L2 → K1 | jump | 192 | +0 | 80% | tp CP1 |  |
| 8 | K1 → K2 | jump | 184 | +16 | 83% | tp CP1 | leave within 0.8s (block crumbles) |
| 9 | K2 → K3 | jump | 200 | -32 | 74% | tp CP1 | leave within 0.8s (block crumbles) |
| 10 | K3 → K4 | crouchjump | 48 | +60 | 31% | tp CP1 |  |
| 11 | K4 → CP2 | jump | 208 | +0 | 87% | tp CP1 |  |
| 12 | CP2 → F1 | jump | 216 | +0 | 90% | tp CP2 |  |
| 13 | F1 → F2 | jump | 176 | +32 | 89% | tp CP2 | leave within 0.8s (block crumbles) |
| 14 | F2 → F3 | crouchjump | 96 | +60 | 63% | tp CP2 | leave within 0.8s (block crumbles) |
| 15 | F3 → F4 | jump | 200 | +0 | 83% | tp CP2 |  |
| 16 | F4 → END | jump | 168 | -48 | 59% | tp CP2 |  |

