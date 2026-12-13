```mermaid
flowchart LR
  %% start: Deploy
  %% goal: Extracted
  Deploy["Street stairs: deploy + EVAC A F0"] --> Hall["Ticket hall F0"]
  Hall --> Landing["Landing F0"]
  Landing --> West["West platform: Pod 1 F0"]
  West --> Mid["Mid platform: booth, Pod 2 F0"]
  Mid --> Booth["Booth {item:h1} F0"]
  Mid --> NLane["North lane F0"]
  Mid --> SLane["South lane F0"]
  NLane --> East["East platform: Pod 3 F0"]
  SLane --> East
  East --> Train["Train car {item:h2} F0"]
  East -->|"↑stairs"| Gantry["Gantry + EVAC B F1"]
  Landing -.->|"↓drop"| NTrench["North trench F-1"]
  NTrench -->|"↑ladder"| Landing
  NTrench -->|"↑ladder"| Mid
  NTrench -->|"↑ladder"| East
  Landing -.->|"↓drop"| STrench["South trench F-1"]
  STrench -->|"↑ladder"| Landing
  STrench -->|"↑ladder"| Mid
  STrench --> Train
  Deploy -->|req:h1+h2| Extracted["Mission success"]
  Gantry -->|req:h1+h2| Extracted
```
