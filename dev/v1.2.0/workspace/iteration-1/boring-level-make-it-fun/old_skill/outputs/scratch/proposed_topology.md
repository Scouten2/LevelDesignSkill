```mermaid
flowchart LR
    %% start: E
    %% goal: VR
    E["1 Entrance hall<br/>vista · 1 · F0"] ==> CH["2 Flooded channel<br/>teach · 1 · F0/F-1"]
    E -. vista .- VR
    CH ==> SY["3 Sluice Yard<br/>combat · 3 · F-1/F0/F1"]
    SY ==> AW["4 Arch walk<br/>rest · 1 · F0"]
    AW ==> TS["5 Twin Sluices<br/>puzzle · 2 · F-1/F0"]
    TS ==> SP["6 The Span<br/>shield intro · 3 · F2"]
    SP -. vista .- TW
    SP -->|"↓ladder 6m"| UA["7 Under the Arches<br/>optional · 2 · F1"]
    UA -->|"↑ladder, flank door"| SW
    SP ==> GH["8 Gatehouse<br/>vantage · 1 · F2"]
    GH ==> SW["9 Spillway<br/>combat · 4 · F0/F1"]
    SW ==> TW["10 Tower stair<br/>rest · 1 · F1→F3"]
    TW ==> DC["11 Dam Crest<br/>combat · 5 · F3/F4"]
    DC ==> VR["12 Valve room<br/>end · 1 · F3"]
    classDef crit stroke-width:3px
    class E,CH,SY,AW,TS,SP,GH,SW,TW,DC,VR crit
```
