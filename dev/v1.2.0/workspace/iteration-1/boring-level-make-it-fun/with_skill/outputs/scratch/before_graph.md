```mermaid
flowchart LR
  %% start: E
  %% goal: V
  E["Entrance hall F1"] --> CA["Corridor A"] --> R1["Room 1"] --> CB["Corridor B"] --> L["Lever room"]
  L --> CC["Corridor C"] --> R2["Room 2"] --> CD["Corridor D"] --> R3["Room 3"] --> V["Valve room"]
  R2 --> SB["Side branch {item:arrows}"]
```
