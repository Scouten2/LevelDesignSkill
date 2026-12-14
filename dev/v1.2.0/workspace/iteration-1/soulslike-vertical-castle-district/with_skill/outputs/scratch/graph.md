```mermaid
flowchart LR
    %% start: BF1
    %% goal: YD
    BF1["Barbican Lantern BF1 · rest · 1 · +12"]
    WW["Wall-walk, broken stair · 2 · +12"]
    LL["Lamplighter's Loft H1 · secret · +7.5"]
    MT["Market Terraces · combat · 4 · +6"]
    BM["Bell Market, crown crash {item:hoist_lever} · 2 · 0"]
    SP["Spine walk · 2 · +8 to +11"]
    CH["Chandler's attic H2 · secret · +8"]
    TU["Tube interior · combat · 4 · +4 to +10"]
    BW["Bell wedge, floor crack · 2 · +10"]
    RF["Guildhall rafters H3 · secret · +5.3"]
    GH["Guildhall {item:gh_bar} · combat · 4 · 0"]
    SA["Sacristy BF2 {item:bell_chock} · rest · 1 · +12"]
    ST["Stump climb · 4 · +12 to +24"]
    CN["Crown nest H4 {item:crown_relic} · secret · +30.5"]
    CR["Cloister roof {item:cloister_ladder} · preview · 1 · +18"]
    YD["Bell Yard {item:warden_slain} · boss · 5 · +12"]
    BF1 ==> WW
    WW -.->|"↓drop 4.5m(one-way)"| MT
    WW -.->|"↓drop 3m(one-way)"| LL
    LL -.->|"one-way door"| MT
    MT ==> BM
    BM -->|"req:hoist_lever"| BF1
    BM ==> SP
    SP -.->|"↓drop 3.5m(one-way)"| CH
    CH -.->|"one-way door"| BM
    SP -.->|"↓drop 4.75m(one-way)"| TU
    TU ==> BW
    BW -.->|"↓drop 4.85m + 5.3m(one-way)"| GH
    BW -.->|"↓drop 4.85m(one-way)"| RF
    RF -.->|"↓drop 5.3m(one-way)"| GH
    GH -->|"req:gh_bar"| BM
    GH ==> SA
    SA -->|"req:bell_chock"| BM
    SA ==> ST
    ST --> CN
    ST ==> CR
    CR -->|"req:cloister_ladder"| SA
    CR -.->|"↓drop 6m(one-way)"| YD
    YD -->|"req:warden_slain"| SA
    BF1 -. vista .- CN
    MT -. vista .- CH
```
