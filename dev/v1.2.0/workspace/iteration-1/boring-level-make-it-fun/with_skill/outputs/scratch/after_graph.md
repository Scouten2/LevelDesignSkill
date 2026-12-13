```mermaid
flowchart LR
  %% start: E
  %% goal: V
  E["Aqueduct Terrace F2"] --> T["Dry Channel F2->F3"] --> Y["Mill Race F3"] --> A["Arcade F3"] --> K["Lock Chamber F3"]
  K -->|drain| KL["Culvert F1"] --> S["Spillway F1/F2"]
  K -->|fill| KH["Scaffold top F4"] --> S
  A -->|climb| O["Overlook F5 {item:arrows}"]
  O -.->|drop| KH
  S --> D["Aqueduct Span F2"] --> C["Cistern F0->F3"] --> V["Valve room F3"]
  E -. vista .- V
```
