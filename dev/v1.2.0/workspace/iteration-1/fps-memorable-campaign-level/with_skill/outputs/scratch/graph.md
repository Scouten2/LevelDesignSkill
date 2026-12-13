```mermaid
flowchart TD
    %% start: A0
    %% goal: B5
    A0["Arrival gallery {start}<br/>vista/rest 1 F0 1.0g"] ==> A1["Foundry floor<br/>combat 3 F0 1.0g"]
    A1 -->|"slag channel: grapple anchors"| A1b["Casting gantry<br/>flank 3 F0 1.0g"]
    A1b --> A2
    A1 ==> A2["Ladderwell<br/>climb, band line 2 F0-F1"]
    A2 ==>|"⇅lift (rest)"| A3["Half Deck A: Plate Shop<br/>combat 4 F2 0.5g"]
    A3 --> A3m["Plate Shop mezzanines<br/>high route 4 F2"]
    A3m --> A3r
    A3 ==> A3r["Shift-change room<br/>rest 1 F2"]
    A3r ==> A4["Truss Garden<br/>air combat 4 F2-F3 0.25g"]
    A4 --> A4s["Outrigger cache {item:shotgun_mod}<br/>secret 2 F3"]
    A4s --> A5
    A4 ==> A5["Collar A<br/>compression 2 F3-F4"]
    A5 ==> H1["Drydock (0 g)<br/>signature fight 5 F4"]
    H1 --> H1i["Inside the hull frames<br/>CQB route 4 F4"]
    H1i --> H2
    H1 ==> H2["Cradle<br/>clamp fight 5 F4"]
    H2 -.->|"↓push off into spoke B (one-way)"| B1["Quarter Deck B hole<br/>the Fall 4 F3 0.25g"]
    B1 -.->|"↓drops 12m+13m (one-way)"| B2["Line gantry 125<br/>breath 2 F3"]
    B2 -.->|"↓drops 10/9/6m (one-way)"| B3["Half Deck B wreck<br/>skirmish 3 F2 0.5g"]
    B3 -.->|"↓counterweight cage (one-way)"| B4["Cage ride / survey<br/>rest 1 F1"]
    B4 ==> B5["Impact Hall {goal}<br/>finale, two bands 5 F0-F1"]
    A0 -. vista .- H2
    A0 -. vista .- B5
    A3r -. vista .- A0
    H2 -. vista .- B5
    classDef crit stroke-width:3px
    class A0,A1,A2,A3,A3r,A4,A5,H1,H2,B1,B2,B3,B4,B5 crit
```
