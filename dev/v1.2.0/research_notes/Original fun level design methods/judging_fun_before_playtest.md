# Judging whether a level will be fun before (and between) real playtests

Scope note: the skill already cites PENS, Lomas, Abuhamdeh & Csikszentmihalyi, Klimmt, Juul, GameFlow, Griesemer and To et al., so they are not repeated here. Research budget was about 20 tool calls. Several primary PDFs could not be fetched (Springer paywall for Desurvire & Wiberg 2009; Pinelle CHI'08 course mirrors now 404; GDC slide decks would not render). Where a claim rests only on a search-result summary and not on text I read, it is marked "(search summary only)".

## 1. Mental simulation, structured critique formats and heuristics (cognitive walkthrough, HEP/PLAY, Pinelle, personas)

### Takeaway
Game-specific heuristic lists exist and catch real problems on a mock-up, but the one head-to-head comparison I could read (HEP, CHI 2004) found that pacing, fatigue and replay problems "would only be found from observing the actual players playing." An agent can run a heuristic pass and a step-by-step persona walkthrough on its own design. It should treat the output as a list of hypotheses for a playtest, not as a fun verdict.

### Cited Findings
- **HEP (Desurvire, Caplan & Toth, CHI 2004).** The full set has four categories: Game Play (16 heuristics), Game Story (8), Mechanics (7) and Usability (12). Method: one "playability evaluator" applied HEP to an early Flash mock-up (screenshots you could navigate). After that, **four** prospective users each took a two-hour one-on-one think-aloud session with probes, followed by a debrief and a satisfaction questionnaire. Each issue got a severity score "based on its consequence and the user's ability to continue with game play." — [Desurvire et al. 2004, CHI LBR](https://hci.rwth-aachen.de/materials/conferences/CHI2004/2p1509.pdf)
- HEP results, quoted: "The total number of issues identified from HEP was greater than the number of issues found from the user study … but the nature of the user study issues were more specific to the game." HEP found four Game Play issues that user testing did not (heuristics 4, 6, 7, 13). On the other side, "user studies identified problems with Game Play Heuristics 1 and 5 which would only be found from observing the actual players playing." GP1 is "Player's fatigue is minimized by varying activities and pacing during game play" and GP5 is "The game is enjoyable to replay." The authors conclude that HEP is "best suited for evaluating general issues in the early development phases with a prototype or mock-up" and should be "combined with user studies." Evidence strength is very weak: n=4 users, one evaluator, one game. — [same](https://hci.rwth-aachen.de/materials/conferences/CHI2004/2p1509.pdf)
- HEP Game Play heuristics that apply directly to a level (verbatim):
  - GP3: "Provide clear goals, present overriding goal early as well as short-term goals throughout play."
  - GP7: "Player is taught skills early that you expect the players to use later, or right before the new skill is needed."
  - GP11: "Player should not experience being penalized repetitively for the same failure."
  - GP12 (part): "Changes the player makes in the game world are persistent and noticeable if they back-track to where they've been before."
  - GP13: "The first player action is painfully obvious and should result in immediate positive feedback."
  - GP15: "Pace the game to apply pressure but not frustrate the player. Vary the difficulty level so that the player has greater challenge as they develop mastery."
  - GP16: "Challenges are positive game experiences, rather than a negative experience (results in their wanting to play more, rather than quitting)."
  - GP10: "The game is fun for the Player first, the designer second and the computer third."
  - Usability 12: "Art should be recognizable to player, and speak to its function."
  — [same](https://hci.rwth-aachen.de/materials/conferences/CHI2004/2p1509.pdf)
- The study's coding scheme for negative experiences can be reused: "any situation where the player was bored, frustrated, or wanted to quit the game". A positive experience was "anything that increased their pleasure, immersion, and the challenge of the game." — [same](https://hci.rwth-aachen.de/materials/conferences/CHI2004/2p1509.pdf)
- **PLAY (Desurvire & Wiberg 2009)** refines HEP so it "can be applied earlier in game development." It was built "progressively over a number of studies and with input and evaluation from video game producers and designers." (search summary only; I could not read the paywalled full text, so I have no sample sizes.) — [Springer LNCS 5621, pp. 557–566](https://doi.org/10.1007%2F978-3-642-02774-1_60)
- **Pinelle, Wong & Stach, CHI 2008.** The authors derived ten game usability heuristics from a structured analysis of usability problem categories found in game reviews. In a preliminary validation, **five evaluators** applied them to a PC game demo. The authors argue that heuristic evaluation "makes no assumptions about tasks", which suits games. (search summary only; I did not retrieve the verbatim list of ten.) — [ACM DOI 10.1145/1357054.1357282](https://unpaywall.org/10.1145%2F1357054.1357282)
- Hodent's *The Gamer's Brain* includes a chapter on usability heuristics in software and games and a section on "usability pillars" for game UX (search summary of the table of contents; not read). — [Hodent foreword/TOC](https://routledge.com/rsc/downloads/Hodent_Foreward.pdf); [GDC podcast with Hodent](https://gdconf.com/news/games-psychology-and-ux-celia-hodent-gdc-podcast-ep-8-0)
- Cognitive walkthrough, as summarised in course slides: an expert imitates a user step by step and asks at each action whether the user would succeed, and why not if they would not (search summary only). — [Game design lecture slides, expert evaluation](https://www.slideshare.net/slideshow/game-design-2-lecture-10-expert-evaluation-slideshare/28340002)
- **Procedural personas (Holmgård et al.).** Game-playing agents whose decisions are driven by weighted utility functions. The paper frames them as "archetypal generative player models" used "as critics for game content." In the AIIDE version, five personas represent five decision-making styles typical of MiniDungeons and "vary solely in the weights of decision-making utilities" (for example treasure, monsters, speed to exit, survival). The authors argue evaluations run fast enough to fit an iterative design process. — [Holmgård et al., Automated Playtesting with Procedural Personas through MCTS with Evolved Heuristics (arXiv 1802.06881)](https://arxiv.org/pdf/1802.06881); [AIIDE: MCTS for Persona Based Player Modeling](https://ojs.aaai.org/index.php/AIIDE/article/view/12849)

### Inferences (procedures for an AI agent; these are my synthesis, not quotes)
- **P1. HEP pass on a level.** For each HEP Game Play heuristic that applies at level scale (GP1, 3, 6, 7, 11, 12, 13, 15, 16, plus Usability 12), write one line: supported, violated or unknown, with the room or beat ID as evidence. Score violations by Desurvire's severity rule (consequence × whether the player can continue).
  *Agent use:* after drafting a beat chart, emit a table with columns heuristic | verdict | evidence location | severity | fix. Mark GP1 (fatigue/pacing variety) and GP5 (replay) as "needs playtest" because the study found only observation catches them.
- **P2. Step-by-step persona walkthrough (cognitive walkthrough adapted).** Walk the critical path beat by beat. At each beat, ask four questions: (a) What does the player think the goal is right now? (b) Can they see or hear the thing they need to act on? (c) Will they link the action to the goal? (d) After acting, is the feedback clear and positive (GP13)? Repeat the walk for several personas, using the MiniDungeons idea that personas differ only in utility weights. Suggested set: first-timer (avoids risk, reads only the obvious), completionist/explorer (values pickups and side spaces), speedrunner (values time to exit, looks for skips), fighter (values kills), and lost player (makes a wrong turn at each fork).
  *Agent use:* write each persona as a weight vector over the level's affordances, trace each persona's likely route on the level graph, and report where a persona has no reward, no decision, or gets stuck.
- **P3. Frame heuristic output as hypotheses.** HEP found more issues, but user testing found the game-specific and pacing ones. The agent should mark each finding "confirmed by structure" (for example, a key is unreachable) or "needs player observation" (for example, the section feels repetitive).

### Gaps
- I could not read Pinelle et al.'s ten heuristics verbatim, Korhonen & Koivisto's playability heuristics, Desurvire & Wiberg's PLAY list or Polson & Lewis's original cognitive walkthrough. All need a direct read before being quoted.
- I found no primary source for "player journey maps", the "moment-to-moment vs minute-to-minute" labels, or any game-specific cognitive-walkthrough validation study.
- Hodent's actual checklist items (usability pillars) were not read.

## 2. How studios run level reviews

### Takeaway
I found plenty of evidence that studios iterate levels through playtests at a weekly-ish cadence (Valve/Portal) and through structural-then-qualitative passes (Bethesda). I found no published, verbatim level-review checklist from Ubisoft, Naughty Dog, Bungie, Respawn or Blizzard in this pass. The strongest documented "review" practice is: playtest early on rough geometry, watch silently, and treat tester failure as the designer's fault.

### Cited Findings
- Valve's Chet Faliszek (Gamasutra interview, 7 Aug 2008) described the designer's stages of denial: "You're an idiot. We got idiots for playtesters." → "I'm an idiot. This is pretty obvious this doesn't work. It's not their fault, it's our fault." An example: "Nobody saw the ladder. The entire playtest broke." On a favoured feature that was cut: "On paper, it looked like a home run. We were not going to give it up." And: "Playtesting is just proof to you. There's no way you can argue with that." — [Game Developer: Valve's Faliszek: Playtesters Aren't Idiots, It's You](https://www.gamedeveloper.com/game-platforms/valve-s-faliszek-playtesters-aren-t-idiots-it-s-you)
- Portal's team had "a very rough version of the first room of the game up and running the first week" and playtested practically every week: playtest on Friday, discuss on Monday, retest the next Friday. Newell calls playtesting Valve's "secret weapon" (secondary: GMTK write-up; search summary). — [GMTK: Valve's "Secret Weapon"](https://gmtk.substack.com/p/valves-secret-weapon)
- Bethesda (Joel Burgess, GDC 2014) describes an iterative level design process used to ship Fallout 3 and Skyrim: structural iteration first, then playtesting and qualitative iteration (search summary; the slides would not render for me). — [Burgess GDC 2014 slides](https://www.slideshare.net/slideshow/3-10gdc2014-iterativeleveldesignprocess/34994256)
- Blockout review goals mentioned in a practitioner blog: placing landmarks, establishing a critical path, "Verify the framing of key objectives, landmarks, and paths" (search summary). — [Corey DeLorenzo, Level Design – Process](https://coreydelorenzo.squarespace.com/designblog/tag/Process)
- An architecture-background designer describes design reviews as sessions where the designer justifies the work and then takes critique from the audience, with a moderator recommended (search summary). — [Game Developer: An Architect's Perspective on Level Design Pre-production](https://gamedeveloper.com/design/an-architect-s-perspective-on-level-design-pre-production)
- Related talks I found but did not read: BioWare's *Mass Effect 2* iterative level design (GDC 2009, Andrusko & Everman) and Arkane Lyon's Dana Nightingale, "Great Level Design is a Studio Wide Effort". — [Game Developer video, ME2](https://gamedeveloper.com/design/video-bioware-s-iterative-level-design-process-for-i-mass-effect-2-i-); [GDC Vault, Nightingale](https://www.gdcvault.com/play/1027369/contactUs)

### Inferences
- **P4. Self-review in the order Bethesda describes.** Pass 1 covers structure only: critical path, landmarks, framing of objectives, reachability. Pass 2 covers quality: pacing, feel, reward. Do not polish a beat whose structure has not passed.
  *Agent use:* run the skill's checker scripts (reachability, lock-and-key) and the framing check before any fun or pacing critique. Report the two passes separately.
- **P5. "Nobody saw the ladder" audit.** For every critical-path affordance (ladder, door, switch, ledge), state where it is first visible from, whether it is lit or framed, and whether anything with stronger contrast competes with it. Use Faliszek's rule: if a tester misses it, the design is wrong, not the tester.
  *Agent use:* list critical affordances, give each a visibility/framing rationale, and flag any that is visible only after the player has already committed past it.
- **P6. "On paper it looked like a home run" flag.** Tag the beats the designer (or the agent) is most attached to and plan a playtest question for each one specifically. Those beats are the most likely to be defended against evidence.
- **P7. Moderated critique format for a self-review.** The agent writes a short justification for each beat (intent, intended player feeling). It then critiques each beat as an adversarial reviewer, keeping the two roles separate.

### Gaps
- I found no primary-source level-review checklist from Ubisoft, Naughty Dog, Bungie, Respawn, Arkane or Blizzard.
- I found no primary source for "the 10-second / 30-second / 5-minute test", "what is the player doing every 30 seconds" or "kill your darlings" as a named level-review practice. The "30 seconds of fun" idea is often attributed to Bungie/Jaime Griesemer, but the skill already cites Griesemer.

## 3. Predictors of fun at level scale (decisions, Lazzaro's keys, etc.)

### Takeaway
At the scale of a single room or beat, the most actionable sourced checks are Meier's "interesting decisions" (trade-offs and situational choices), Lazzaro's four keys (to check which kinds of fun a level offers) and HEP GP13/GP15/GP16. None of these has been validated as a predictor of level fun.

### Cited Findings
- Sid Meier's GDC 2012 talk "Interesting Decisions" revisits his 1989 line that a game is a series of interesting decisions. Characteristics listed in coverage include trade-offs, long-term vs short-term benefit, customisation, and "Situational: The decision is highly dependent upon your current situation." Meier acknowledged puzzle and rhythm games as apparent exceptions (secondary coverage, search summary). — [Game Developer: GDC 2012 Sid Meier on how to see games as sets of interesting decisions](https://gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions); [GDC Vault: Interesting Decisions](https://gdcvault.com/play/1015756/Interesting); [Escapist](https://www.escapistmagazine.com/v2/gdc-2012-sid-meier-sees-interesting-decisions-even-in-rhythm-games/)
- Lazzaro's four keys (her chapter in *Game Usability*, 2008):
  - Hard Fun: challenge and mastery, leading to fiero.
  - Easy Fun: novelty, exploration, role play, imagination.
  - Serious Fun: changing the player's internal state, or doing real work.
  - People Fun: social interaction.
  The claim that "best-selling games usually offer at least three of the four" comes from a third-party blog (Yu-kai Chou), not from Lazzaro. — [Lazzaro, Game Usability 2008 ch. 20](https://edisciplinas.usp.br/pluginfile.php/7739573/mod_resource/content/1/Game_Usability_2008_cap20_Nicole_Lazzaro.pdf); [Yu-kai Chou blog, secondary](https://yukaichou.com/behavioral-design/4-keys-2-fun-part-1-4/)

### Inferences
- **P8. Decision census per beat.** For each beat, list the decisions available. Count a decision as "interesting" only if it has a trade-off (each option costs something) and its best answer depends on the situation (it changes with player state or enemy placement). Flag a beat with zero interesting decisions unless it is deliberately a rest, spectacle or execution beat.
  *Agent use:* add a column to the beat chart with decisions, trade-off (y/n) and situational (y/n). Flag runs of three or more consecutive beats with no interesting decision.
- **P9. Four-keys coverage.** Tag each beat with the key(s) it serves: Hard (a skill test with a clear win), Easy (something to discover or poke at), People (co-op or competitive interaction, if relevant), Serious (rarely relevant at level scale). Check that the mix matches the brief, for example an exploration level with no Easy-Fun beats.
- **P10. HEP pacing triad as a check.** GP13 (first action obvious and rewarded), GP15 (pressure without frustration, rising with mastery) and GP16 (failure makes the player want to retry) work as pass/fail questions on the opening beat, the difficulty curve and every fail state.

### Gaps
- I did not read Schell's lens text directly, so I cannot cite which lenses apply to levels. Csikszentmihalyi→Jenova Chen flow and Koster's "fun is learning" were not re-sourced in this pass. Swink was not covered.
- I found no study validating decision density or interesting-decision counts as a predictor of player-rated fun at level scale.

## 4. How reliable are designer predictions of difficulty and fun?

### Takeaway
I found no controlled study that measures designer estimates against playtest data. Practitioner testimony is consistent (Valve: "it's our fault"), and the HEP comparison shows that expert review misses pacing and replay problems. AI-player studies give the best quantitative evidence, and they suggest that predictions are reliable for *relative ranking* of levels, not for absolute difficulty.

### Cited Findings
- Faliszek's account of designers blaming playtesters until they accept the fault was theirs, and the "Nobody saw the ladder. The entire playtest broke." example. — [Game Developer 2008](https://www.gamedeveloper.com/game-platforms/valve-s-faliszek-playtesters-aren-t-idiots-it-s-you)
- In HEP 2004, expert heuristic review missed fatigue/pacing (GP1) and replayability (GP5) issues that observation found (n=4). — [Desurvire et al. 2004](https://hci.rwth-aachen.de/materials/conferences/CHI2004/2p1509.pdf)
- Practitioner forum posts describe the curse-of-knowledge effect: a designer "know[s] all the secrets, so you are a terrible judge of difficulty". This is forum opinion, not research. — [gamedev.net thread](https://gamedev.net/forums/topic/720143-what-makes-a-puzzle-game-feel-clever-instead-of-frustrating/5475426/)
- Left 4 Dead's first internal playtest reportedly went badly enough that Newell asked "Why don't I just play Counter-Strike instead?" (press report, search summary). — [Yahoo/press](https://tech.yahoo.com/general/articles/left-4-deads-first-internal-114317506.html)

### Inferences
- **P11. Assume you underestimate difficulty and over-trust visibility.** When the agent judges difficulty or clarity, it should simulate a player with none of the designer's knowledge: no map, no knowledge of where the key is, first attempt. Any step that needs knowledge the level has not shown counts as a risk. Report difficulty as a ranking against other levels or beats, not an absolute number.

### Gaps
- I did not find primary data from King or Rovio comparing designer difficulty estimates with live pass rates, beyond the Rovio collaboration in section 5.
- I did not find psychology-literature evidence specific to games on the curse of knowledge.
- I did not find a Valve primary quote saying designers are bad at predicting.

## 5. Automated and simulated playtesting for judging fun and difficulty

### Takeaway
AI-player features predict human pass rate and churn across many levels (Rovio, 168 levels, about 95k players). LLM agents' failure rates correlate with human difficulty (r up to .62 on Wordle and .87 on Slay the Spire Act 1 bosses). Two lessons transfer directly. First, human-like (not optimal) agents predict better. Second, an agent's best-case runs can predict human results better than its average runs. Use these methods to rank levels against each other, not to score a single level in isolation.

### Cited Findings
- **Roohi, Guckelsberger, Relas, Heiskanen, Takatalo & Hämäläinen (CHI PLAY 2021, PACM HCI 5).** They predict difficulty (pass rate) and engagement (churn: "the portion of players that stopped playing for at least seven days after trying the level") from AI-agent gameplay features. Ground truth is the pass and churn rates of **95,266 human players** over the **first 168 levels of Angry Birds Dream Blast**, collected with Rovio. DRL-enhanced MCTS plus a reduced feature set gave the best results (pass-rate MSE about 0.0142 vs 0.0189 for the original DRL approach, 5-fold CV). The original agents were given "4 times the moves available to human players". Key quote: "whenever there is a high variability in AI performance that does not match human players' ground truth, an AI agent's best-case behavior can be a stronger predictor of human play than the agent's average behavior." Stated use: "to detect new game levels with inappropriate difficulty … before presenting the levels to human playtesters." Limitations: a single game, 168 levels. — [arXiv 2107.12061](https://arxiv.org/pdf/2107.12061)
- **Xiao & Yang 2024, "LLMs May Not Be Human-Level Players, But They Can Be Testers".**
  - Wordle: 529 puzzles against human averages from over 600,000 plays; 20 trials per puzzle per agent. GPT-4 with CoT plus expert strategies gave r = .624 (p < .001) with human guesses. The near-optimal information-theory solver gave r = .075 (not significant).
  - Slay the Spire bosses: GPT-4 CoT r = .871 (Act 1) and .710 (Act 2). An expert rule-based AI reached .742 on Act 1.
  - LLMs played below human level, so the authors had to compensate (guess cap raised to 12, a stronger deck).
  - Quote: "the focus should be on determining the relative difficulty and its scaling among a series of challenges". LLMs may be unsuitable for "assessing the difficulty of a single isolated challenge."
  - Limits: isolated challenges only, text-only, two games.
  — [arXiv 2410.02829](https://arxiv.org/html/2410.02829v1)
- **Holmgård et al. procedural personas.** Utility-weighted MCTS personas used as automated critics of MiniDungeons levels (details in section 1). — [arXiv 1802.06881](https://arxiv.org/pdf/1802.06881)
- **Newer LLM work (search summaries only, not read).**
  - Fu & Sato (2025) use ChatGPT to evaluate a nonlinear Souls-like sandbox level, comparing it with manual assessment. — [J-STAGE ICT Application Research](https://www.jstage.jst.go.jp/article/iar/3/0/3_49/_article/-char/en)
  - "Fly, Fail, Fix" pairs an RL playtester with a multimodal LLM that repairs Flappy Bird level generators toward a target score. — [arXiv 2507.12666](https://arxiv.org/html/2507.12666v1)
  - I found no 2025 paper that directly benchmarks LLM level critique against human playtests.

### Inferences
- **P12. Relative-difficulty ranking by simulated play.** When the agent can simulate (a grid solver or the skill's reach checkers), it should compute per-level solver metrics: number of solutions, shortest solution length, branching or dead-ends, moves to the first irreversible mistake. It should then rank the levels and check that the ranking matches the intended curve. Do not claim an absolute difficulty.
  *Agent use:* run the checker scripts over every level in a set, sort by metric, and flag inversions against the planned order.
- **P13. Use human-like agents, not optimal ones.** An optimal solver's difficulty barely correlated with humans (Wordle solver r = .075). The agent should simulate with bounded look-ahead or heuristic play (a "first-timer" policy), not only optimal search.
- **P14. Look at best-case and spread, not only the mean.** Report the best of N simulated runs alongside the mean, and the variance. High variance signals that luck or a hidden trick dominates.
- **P15. Persona weight sweep.** Re-run the route trace under five persona weight vectors (P2). A level where every persona takes the same route and gets the same rewards offers few meaningful choices.

### Gaps
- I found no validated method for predicting *fun* (as opposed to pass rate or churn) from agent play. Churn is the closest proxy, and Roohi et al. report that churn predictions barely improved with their extensions.
- Results come from casual and puzzle games (match-3, Wordle, a card roguelike, MiniDungeons). Transfer to 3D action levels is not shown.
