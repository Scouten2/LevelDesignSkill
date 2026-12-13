```mermaid
flowchart TD
  %% start: L1
  %% goal: BA
  L1["Lantern 1: Gate Ward bonfire F0 0m {start}"]
  GS["Gate Square F0 0m"]
  TL["Tanner's Lane bridge +10m"]
  DR["Dye-works roof F1 +6m"]
  MK["Market Terrace F1 +6m"]
  MG["Market gatehouse winch F1 {item:s1_winch}"]
  GA["Grate alley F1"]
  CI["Cistern F-1 -6m optional {item:s2_ladder}"]
  SC["Scaffold climb F1 to +10.5 optional"]
  BH["Burned house stairs F1 to +10.5"]
  RT["Rooftops +10.5m archers"]
  L2["Lantern 2: Chapel terrace F2 +12m"]
  CG["Cloister garden F2 +12m"]
  BF["Belfry floor F3 +18m mini-boss {item:s3_hoist}"]
  BW["Bell-ringer ledges F2.5 optional"]
  TB["Tower balcony reward +14m"]
  RP["Ramparts F3 +18m ballista tower"]
  RB["Raised bridge end F3 +18m"]
  BU["Buttress roof +13.5m"]
  AP["Drain apron +8m"]
  DM["Lantern 3: Drain mouth +8m"]
  KS["Keep stair +8 to +24m {item:s4_bridge}"]
  KG["Keep gatehouse F4 +24m"]
  BA["Boss: Bell Court F4 +24m {goal} {item:s5_lift}"]

  L1 --- GS
  GS --- TL
  TL -.->|drop 4m| DR
  DR --- MK
  MK --- MG
  MG -->|req:s1_winch| GS
  MK --- GA
  GA -.->|drop 5m| CI
  CI -->|req:s2_ladder| GS
  MK --- SC
  SC --- RT
  MK --- BH
  BH --- RT
  RT -.->|drop 4.5m| MK
  RT --- L2
  L2 --- CG
  L2 --- BF
  BF -->|req:s3_hoist| L2
  BF -.->|drop 3.5m| BW
  BW -.->|drop| CG
  BW -.->|oneway jumps| TB
  TB -.->|oneway door| MK
  BF --- RP
  RP --- RB
  RB -.->|drop 4.5m| BU
  RB -.->|drop 10m costly| AP
  BU -.->|drop 5.5m| DM
  AP --- DM
  DM --- KS
  KS --- KG
  KG -->|req:s4_bridge| RB
  KG --- BA
  BA -->|req:s5_lift| GS
  L2 -. vista .- BU
  L1 -. vista .- SC
```
