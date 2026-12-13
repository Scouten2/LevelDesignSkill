```mermaid
flowchart LR
    %% start: A0
    %% goal: G
    A0["Arrival dock · rest 1 · F1"] ==> A1["Observation deck · vista 1 · F1"]
    A1 ==> A2["Baffle Gallery · combat 3 · F0-F1"]
    A2 ==>|"stairs"| A3H["Calibration Walk · timed crossing 2 · F2"]
    A2 -.->|"↓drop 6m(one-way)"| A3L["Under-lane deck · guarded 2 · F0"]
    A3H --> O1["Lane Cage {item:armour_cell} · optional · F2"]
    A3H ==> A4T["Port Tower vantage · F2"]
    A3L ==>|"grapple + jump climb"| A4T
    A4T ==> A5["Plate Yard {item:shelter_open} · combat 4 · F0-F2"]
    A5 -->|"req:shelter_open"| O2["Workers' Shelter {item:rifle_mod} · secret · F1"]
    A5 ==> A6["Crane Cab {item:crane_cut} · think 2 · F2"]
    A6 ==>|"req:crane_cut"| A7["Port Bow Scaffold · rest 1 · F2"]
    A6 -->|"req:crane_cut"| A8["Turn arena · combat 5 · F0-F2"]
    A7 ==> A8
    A8 ==> A8S["Starboard tower bait {item:aim_S} · F1-F2"]
    A8S ==> A9["Muzzle Arm · F1"]
    A9 -.->|"req:aim_S, oneway grapple into muzzle"| A10["Bore mouth · rest 2 · inside"]
    A10 ==> A11["Bore run · timed 4 · inside"]
    A10 --> O3["Service tunnel · safe slow route · inside"]
    O3 --> A11
    A11 ==>|"↑ladder 30m"| A12["Breech shaft · rest 2"]
    A12 ==> A13["Director deck {item:carrier_down} · combat 5 · D0-D2"]
    A13 ==>|"req:carrier_down"| G["Lighter pad · goal · F2"]
    A13 -->|"⇅lift shortcut, req:carrier_down"| A7
    A7 -->|"req:carrier_down"| G
    A7 -. vista .- A1
    classDef crit stroke-width:3px
    class A0,A1,A2,A3H,A4T,A5,A6,A7,A8,A8S,A9,A10,A11,A12,A13,G crit
```
