# How professional game and level designers generate original level ideas (ideation and idea development)

Scope note: this goes beyond what the skill already cites (Hayashida's kishotenketsu, Taylor's ten principles, Valve's Portal 2 Game Informer piece, Birdwell's Cabal, Fujibayashi's BotW 2D prototype, Hodent). About 20 tool calls were used, so studios the brief lists but which got no primary-source hit are recorded under Gaps rather than filled from memory. Quotes below are only ones I actually read on the cited page. Where a quote comes from a search-engine summary rather than a page I fetched, it says so.

## 1. How do Nintendo teams generate and select level ideas?

### Takeaway
The best-documented Nintendo process is Super Mario Bros. Wonder. It ran in this order:
1. A team-wide, cross-discipline idea dump on sticky notes, which produced over 2,000 ideas.
2. Immediate prototypes of promising notes.
3. A director veto for any idea that "would be no different from previous games".
4. Picking a few winners from a large prototype pool (for example, 50+ badge prototypes went in and only the top picks shipped).
5. Pushing each survivor "to the extreme".

TotK shows a second pattern: new mechanics found by recombining the previous game's existing parts and repurposing debug tools.

### Cited Findings
- **Idea quota from every discipline.** Wonder staff wrote gameplay ideas on sticky notes, including ideas outside their own field. "Everyone from programmers to designers and sound designers joined in." Hayashida counted the notes before the interview: "over 2,000!" — [Nintendo Ask the Developer Vol. 11, Super Mario Bros. Wonder, Part 1](https://www.nintendo.com/sg/interview/aqmx/index.html)
- **Prototype immediately.** "we made prototypes on the spot." (Hayashida) — [Ask the Developer, Wonder Part 1](https://www.nintendo.com/sg/interview/aqmx/index.html)
- **Novelty veto, then reframe.** The first Wonder Flower concept, proposed by Sato, warped the player to another place. Tezuka rejected it: "Warping somewhere else would be no different from previous games." He then asked whether the course itself could transform without the player warping. That question led to twisting, bending pipes, which became a key mechanic. — [Ask the Developer, Wonder Part 1](https://www.nintendo.com/sg/interview/aqmx/index.html)
- **Push ideas to extremes.** Mouri: "first, you've got to take everything to the extreme." Kondo pushed a rain idea from a small effect to "transform the entire screen more dramatically so that we get heavy rainfall". — [Ask the Developer, Wonder Part 1](https://www.nintendo.com/sg/interview/aqmx/index.html)
- **Keep trust in core rules while bending everything else.** Sato: players are "confident that shells we kick will bounce back if they hit one", and keeping that trust is "crucial". The team didn't drop ideas just because they clashed with the existing look; it built a world that could include them. — [Ask the Developer, Wonder Part 1](https://www.nintendo.com/sg/interview/aqmx/index.html)
- **Some notable ideas were cut.** Kondo proposed a life-sized, eight-heads-tall live-action Mario, and it was never used. — [Ask the Developer, Wonder Part 1](https://www.nintendo.com/sg/interview/aqmx/index.html); [TechRadar](https://techradar.com/gaming/nintendo-switch/super-mario-bros-wonder-devs-had-over-2000-ideas-for-the-game-including-the-addition-of-an-enormous-live-action-mario-that-didnt-make-the-cut)
- **Choose from a large prototype pool.** Mouri on the badges: "These were the top picks from more than 50 prototypes." Kondo said the team reviewed "every single one" of the ideas. — [Ask the Developer, Wonder Part 3](https://www.nintendo.com/sg/interview/aqmx/03.html); [Part 2](https://www.nintendo.com/sg/interview/aqmx/02.html)
- **Kill expensive ideas even after real investment.** The team spent "about six months seriously developing live commentary" (Hayashida) and then "had to let it go" (Tezuka). — [Ask the Developer, Wonder Part 3](https://www.nintendo.com/sg/interview/aqmx/03.html)
- **Derive ideas from the goals.** Elephant Mario came from an idea-sharing session. Mouri started from the gameplay goals and asked "What checks all three of those boxes? An elephant, of course!" — [Ask the Developer, Wonder Part 2](https://www.nintendo.com/sg/interview/aqmx/02.html)
- **Open meetings.** Tezuka: "we made it a rule to open meetings to the entire development team so that anyone could join at any time." — [Ask the Developer, Wonder Part 2](https://www.nintendo.com/sg/interview/aqmx/02.html)
- **Use another discipline's lens to find a level theme.** Kondo: "I've always wanted to try something along the lines of having the entire course come alive like a musical." The team first tested it with Piranha Plants coming out of their pipes in sync with the music. Level designers then built courses where pipes and platforms move to the rhythm. When designers and sound staff didn't understand each other's craft, the sound team got hands-on with level design. One course idea (Ninji Jump Party) was then generalised into a badge (Rhythm Jump) so it could carry over to other courses. — [Ask the Developer, Wonder Part 3](https://www.nintendo.com/sg/interview/aqmx/03.html)
- **Late convergence.** Kondo: "It was within the final six months to a year of development that a unified direction for the game took shape". — [Ask the Developer, Wonder Part 2](https://www.nintendo.com/sg/interview/aqmx/02.html)
- **Recombine existing parts and repurpose debug tools (TotK).** Fujibayashi built vehicles using only parts from the previous game to pitch Ultrahand: "I tried creating vehicles using only the mechanisms and parts available in the previous game and presented them." Ascend "was actually the result of a debug feature". This is from a search summary of the Ask the Developer pages, not a page I fetched. — [Ask the Developer, TotK](https://www.nintendo.com/sg/interview/totk/04.html); [Siliconera summary](https://www.siliconera.com/new-tears-of-the-kingdom-ask-the-developer-discusses-building-and-fusing/)
- **Constraint pruning (3D World).** Miyamoto: "Deciding on a multiplayer mode immediately eliminated several options." Koizumi: "We started by ruling out split-screen." — [Iwata Asks, Super Mario 3D World](https://iwataasks.nintendo.com/interviews/wiiu/super-mario-3d-world/0/2)
- **Density as a kingdom-design target (Odyssey).** Motokura described kingdoms as sandbox spaces that pack many gameplay elements into a relatively small area. This is a search summary; I did not read the exact quote. — [Game Informer 2017](https://gameinformer.com/b/news/archive/2017/06/17/marios-developers-on-hat-capture-and-peachs-love-for-mario)

### Inferences (with "how an AI agent would apply this")
- **Idea quota, then cull.** Generate 30 or more one-line level ideas from deliberately different "lenses": sound/rhythm, art, enemy AI, physics, UI, camera, story. Then prototype or simulate the top 5 to 10 and keep only 1 to 3.
  - *Agent:* before drafting a level, list 20 or more seeds tagged by lens, score them, and expand only the top few.
- **Novelty veto.** For each seed, ask Tezuka's question: "Is this no different from previous games?" If yes, reframe it. Ask "what if the space itself did this instead of moving the player?"
  - *Agent:* run a "nearest-cliché" check for each idea. Name the existing game or level it most resembles, and if it is a near-copy, mutate the subject. For example, change the player moving into the level transforming.
- **Extreme push.** Take each kept idea to its maximum intensity (whole screen, whole level) before scaling it back.
  - *Agent:* write a "10x version" of each idea, then pick the scale that remains readable.
- **Stable core, mutable surface.** Write down the 2 or 3 rules the player must be able to trust (Sato's shells bouncing off pipes), and allow any twist that doesn't break them.
  - *Agent:* list the invariant rules in the level brief and check each twist against them.
- **Generalise winners.** If a one-off level gimmick is strong, consider making it a reusable modifier (Ninji Jump Party became the Rhythm Jump badge).
- **Recombine the existing toolbox.** Build new set-pieces only from existing parts (Fujibayashi's vehicles) before inventing new assets.
  - *Agent:* make one design pass that may use only the existing tileset and mechanics.

### Gaps
- I did not reach a primary source for Odyssey's "kingdom derived from captures" ideation, Kirby, Pikmin, or BotW/TotK shrine-specific ideation. The TotK search returned only Ultrahand, Fuse and Ascend origins.
- I did not find 3D World's "gimmick-per-course" method in the Iwata Asks page I fetched (page 0/2). Other pages may cover it.
- The figure "2,000" refers to all Wonder ideas, not to Wonder Flower ideas specifically. Secondary sources give "1,000–2,000" ([GameSpot](https://www.GameSpot.com/articles/super-mario-bros-wonder-devs-on-breaking-the-rules-of-mario-to-inspire-new-ideas/1100-6517696/)).

## 2. How do puzzle designers find mechanics and puzzles?

### Takeaway
The leading puzzle designers treat puzzles as found inside a system, not invented from scratch. Their shared loop:
1. Explore the mechanic in a playground.
2. Find a surprising interaction (enumerating mechanic pairs systematically, trying extreme geometry, and looking for moments where something "almost happens").
3. Reverse-engineer a minimal level that forces that interaction.
4. Cut anything whose intended solution can be bypassed, or that needs an overly specific setup.

Traynor's numbers show the scale of culling: 364 shipped puzzles out of roughly 964 drafts.

### Cited Findings
- **Traynor's "Finding puzzle ideas" checklist** (GDC 2024 slides, verbatim bullets). — [Traynor, "System-Centric Puzzle Design in Patrick's Parabox", GDC 2024 slides](https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Traynor_Patrick_SystemCentricPuzzle.pdf); [GDC Vault session](https://gdcvault.com/play/1034267/System-Centric-Puzzle-Design-in)
  - "Find an interaction and force it"
  - "How to find interactions? ● Play around and explore mechanics ● Playground and test levels ● Enumerate mechanic pairs (Clone+Empty, Clone+Eat, Clone+Transfer, Clone+Possess, Clone+InfExit, ...)"
  - "Try interesting or extreme geometry"
  - "'Things almost happen' moments"
  - "'Show' levels"
  - "Investigate variations"
  - "Lots of digging"
  - "364 shipping puzzles, over 600 unused drafts"
  - "One heuristic of a good puzzle system: Number of puzzles you can make in it."
- **Traynor on purpose.** "the purpose of the system is not to make cool puzzles. The purpose of the puzzles is to showcase this cool system!" The goal is "To showcase/communicate, not challenge/stump." — [Traynor GDC 2024 slides](https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Traynor_Patrick_SystemCentricPuzzle.pdf)
- **Traynor's simplification and curriculum operations.** He "Simplified puzzles as much as possible", "Made puzzles as easy as possible while still showing their idea", "Removed some solution steps", "Trimmed possibility space". The sequence-editing operations were "Insert, modify, delete, reorder, optionalize". Mechanic iteration happened through "Natural extensions: Weighted boxes, Shielded boxes, Sticky boxes". The slides also list an earlier Traynor talk, "Puzzle Level Idea Strategies". — [Traynor GDC 2024 slides](https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Traynor_Patrick_SystemCentricPuzzle.pdf)
- **Traynor's playtest protocol.** "Fresh playtesters each time", "Non-expert players", "Batches of 1 or 2", "Play the full game", "Watched entire video before doing changes". He ran about 15 full-game narrated video playtests and "Did not reach diminishing returns!" — [Traynor GDC 2024 slides](https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Traynor_Patrick_SystemCentricPuzzle.pdf)
- **Teikari (Baba Is You): interaction first, then reverse-engineer.** He went looking for "surprising/amusing interactions" between rules. "Once I thought I had found one, I reverse-engineered a level that required the use of that interaction, and determined that way whether the idea was any good." After adding each new word, he first built "the most obvious level ideas that came from it." — [Game Developer, "Designing Baba Is You's delightfully innovative rule-writing system"](https://www.gamedeveloper.com/design/designing-i-baba-is-you-i-s-delightfully-innovative-rule-writing-system)
- **Teikari's cut criteria.** He cut a level when "designing a level that showcased the word interaction ... without the player being able to ignore and solve the level via other means turned out to be too tough". He also cut levels when "the setup for the intended solution turning out to be overly specific." He warned that "levels very easily become overwhelming as the number of initially-active rules increases." "Variant" levels "were often based on tester-found alternative solutions." — [Game Developer](https://www.gamedeveloper.com/design/designing-i-baba-is-you-i-s-delightfully-innovative-rule-writing-system)
- **Blow (The Witness/Braid): exploration over top-down design.** On The Witness's line rule: "that's something that came from exploration, not from a top-down decision about what I wanted the puzzles to be". Exploring the mechanic "led to a lot of interesting mechanics before I even knew what any of the puzzles were". On testing a mechanic against the whole game: "you will get an incomplete answer unless you test it with everything in your world". "I care about completeness a lot." He frames surprise as information: "Surprise is sort of the same thing as the information content of a message". — [Game Developer, "IndieCade: Inside Jonathan Blow's puzzle design process"](https://gamedeveloper.com/design/indiecade-inside-jonathan-blow-s-puzzle-design-process)
- **Blow and ten Bosch, "Designing to Reveal the Nature of the Universe" (IndieCade 2011).** Reported paraphrase: if you drill far enough into a mechanic you strike a "fundamental truth" the designer did not create. Ten Bosch: "By inspecting the structure of a system in this way, we can find the core ideas of the system". Both are from search summaries; I did not read a transcript. — [Marc ten Bosch blog](https://marctenbosch.com/news/page/13/); [MCV coverage](https://mcvuk.com/development-news/blow-braid-designed-itself)

### Inferences (with "how an AI agent would apply this")
- **Pair enumeration (Traynor).** List every mechanic and element, generate all N×N pairs (and selected triples), and write one sentence per pair on "what happens when these meet". Keep the pairs whose outcome is surprising but follows from the rules.
  - *Agent:* make this an explicit table step before laying out any puzzle level.
- **"Force the interaction" by reverse engineering (Traynor and Teikari).** Start from the final state or insight move, then add walls and blockers until every other route fails. Verify with a solver or BFS that the intended insight is necessary.
  - *Agent:* use the skill's grid-puzzle checker or a BFS solver to confirm there are no bypass solutions. If unintended solutions exist, either block them or turn them into a "variant" level, as Teikari did.
- **Extreme-geometry and "almost happens" probes.** Mutate the board to extremes (1-wide corridors, huge open rooms, self-referential or recursive placement, items at boundaries) and note any state where a rule nearly fires. Those near-misses are puzzle seeds.
- **Minimise to the insight.** After a puzzle works, delete steps and cells until removing anything breaks the idea (Traynor's "as easy as possible while still showing their idea").
- **Cut rules.** Cut a puzzle if (a) the insight can be bypassed, (b) the setup is overly specific or contrived, or (c) too many rules are active at once.
- **Completeness test (Blow).** Check each new mechanic against every existing element. Every mechanic×element cell is either a puzzle seed or a bug.
- **Over-generate.** Aim for about 2 to 3 drafts per shipped puzzle (Traynor: 364 shipped from roughly 964).

### Gaps
- I did not read primary process statements from Alan Hazelden, Stephen Lavelle/increpare, Stephen's Sausage Roll, Thekla's other designers, or Toby Fox. Search found no Hazelden process post. The Electron Dance interview may cover it.
- I found no source for the exact phrase "puzzles found not invented". Blow's "came from exploration, not from a top-down decision" is the closest primary statement.
- I did not read the content of Traynor's earlier "Puzzle Level Idea Strategies" talk; it is only listed in his slides.
- Teikari's MiXiT 2021 talk on level ideation, "Creating Baba Is You" ([MiXiT](https://mixitconf.org/en/2021/creating-baba-is-you)), was not transcribed.

## 3. How do Valve, Respawn, Arkane, IOI, FromSoftware, Hazelight and other AAA studios generate ideas?

### Takeaway
Respawn's "action blocks" are the clearest AAA idea-generation method on record:
1. One designer builds an unconstrained, placeholder-art prototype in a few days to a week.
2. The team makes 100 to 200 of them.
3. The team reviews them all, keeps the standouts, and stitches them into a campaign.

Effect and Cause (Titanfall 2) grew from a time-travel mechanic designer Jake Keating had wanted to explore since before Titanfall. Hazelight's rule is that most levels give the players a new mechanic. Arkane's Clockwork Mansion came from an outside-art reference: Bob Potts' kinetic sculptures, where one movement source drives the whole piece.

### Cited Findings
- **Respawn action blocks.** Vince Zampella: the process "is looking at the mechanics of a game and letting the designers free". Blocks are "generally made by one person". The rules are "Don't get attached to this, because it might go nowhere", "There are no constraints", and "Take a week, take a few days to make something fun." Everything is "placeholder". The team made roughly 100 to 200 blocks and kept only the standouts. — [Game Developer, "Understanding Titanfall 2's action block level prototyping process"](https://www.gamedeveloper.com/design/understanding-i-titanfall-2-i-s-action-block-level-prototyping-process); see also [80.lv, GDC18 "Designing Titanfall levels with action blocks"](https://80.lv/articles/gdc18-designing-titanfall-levels-with-action-blocks)
- **Game-jam framing.** About 20 campaign designers were freed to experiment with one rule: it had to fit the campaign. The resulting "discrete prototypes" were later stitched together into the campaign. These are search summaries. — [GamesRadar, "The making of Titanfall 2"](https://www.gamesradar.com/uk/the-making-of-titanfall-2-how-building-blocks-buddy-robots-and-half-life-led-to-one-of-the-freshest-fps-in-years/); [PC Gamer](https://www.pcgamer.com/titanfall-2-singleplayer-features-platforming-puzzles-and-a-big-friendly-bot)
- **Effect and Cause.** Keating had wanted to explore the time-shift mechanic since before the Titanfall series existed. It needed at least two major revisions. — [Game Developer](https://gamedeveloper.com/design/the-idea-for-i-titanfall-2-i-s-most-iconic-level-predates-the-series-itself); [Vice](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2). The claim that it came from a specific action block appears only on an unofficial wiki sandbox page and is **unverified**.
- **Hazelight (It Takes Two).** Fares, in the narrated trailer: "Most of the levels in this game will have May and Cody using a new mechanic". Reviews describe a pattern: introduce a new mechanic per chapter, iterate on it briefly, move on. This is from search summaries; I found no primary interview explaining the reasoning. — [Destructoid, "Every scene is unique"](https://www.destructoid.com/every-scene-is-unique-in-the-co-op-adventure-it-takes-two/); [GameSpot review](https://Www.gamespot.com/reviews/it-takes-two-review/1900-6417655/)
- **Arkane, Clockwork Mansion.** Built by level designer Dana Nightingale with level architect David Di Giacomo. Di Giacomo has cited Bob Potts' kinetic sculptures as a main inspiration, specifically one movement source driving a whole sculpture. In Arkane's split of roles, the level architect keeps the architecture plausible and the level designer ensures players can understand the space and plan. — [Game Developer deep dive](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion); [HyperX blog on Nightingale's prototypes](https://blog.hyperx.com/article/12251/deathloops-campaign-director-reveals-prototypes-for-dishonored-2s-clockwork-mansion-level); [Bethesda, "Designing an Arkane game level"](https://bethesda.net/en-US/news/designing-an-arkane-game-level)

### Inferences (with "how an AI agent would apply this")
- **Action-block sprint.** Generate many small, self-contained "fun blocks" (one encounter or traversal idea each, placeholder art, explicitly disposable). Then review them all and only afterwards stitch the best into a level sequence.
  - *Agent:* produce 8 to 12 one-room blocks as short specs, rank them, and assemble the level from the top 3 to 5 with connective tissue.
- **One rule plus no attachment.** Apply exactly one constraint ("must fit the campaign/theme") and no others during generation. Add constraints only at selection time.
- **One new mechanic per level (Hazelight model).** For a campaign, assign each level one fresh verb or toy. Introduce it, vary it a few times, and retire it before it goes stale.
  - *Agent:* keep a ledger of mechanics introduced per level and flag reuse unless reuse is intended.
- **Borrow a real-world mechanism as the level's engine.** Use something like a kinetic sculpture, clockwork, a tide or a factory line. Ask "what single driver moves the whole space?"
  - *Agent:* pick an outside-domain reference object and map its moving parts to level geometry and states.
- **Carry a long-held "dream mechanic"** (Keating's time-shift). When the project's verbs allow it, ask whether an unusual mechanic can be the spine of exactly one level.

### Gaps
- I found no primary sources this session for:
  - Valve: Portal/Portal 2 chamber ideation beyond the existing citations, HL2, HL: Alyx.
  - IOI (Hitman sandbox ideation), FromSoftware (interconnected-world ideation), Naughty Dog, Insomniac, Media Molecule, Mojang, Remedy (Control, Alan Wake 2), Team Cherry.
- These were left out rather than filled from memory. Candidate sources include Noclip's Dishonored and Hitman documentaries, GDC talks by IOI on Hitman level design, and Hazelight GDC talks.
- I found no primary source that Hazelight "never reuses" mechanics. The primary wording is "Most of the levels ... a new mechanic".

## 4. Which generic creativity methods do designers use, and what does research say about ideation quality?

### Takeaway
The process evidence above converges on a small set of methods:
- **Quantity, then cull:** Wonder's 2,000+ notes and 50+ badge prototypes, Traynor's roughly 964 drafts for 364 puzzles, Respawn's 100 to 200 blocks.
- **Parallel rather than serial prototypes.**
- **Explicit novelty checks.**
- **Systematic combination:** mechanic pairs.
- **Cross-domain lenses.**

Design research supports two parts of this. Designers fixate on examples they have seen, even flawed ones (Jansson and Smith 1991). Producing several prototypes in parallel gives better and more diverse results than refining one serially (Dow et al. 2010), though the effect may depend on the type of task.

### Cited Findings
- **Design fixation.** Jansson and Smith (1991, *Design Studies* 12(1)) define fixation as "a blind adherence to a set of ideas or concepts limiting the output of conceptual design". Designers shown an example solution reproduced its features, even flawed ones, more than controls did. The effect also appeared with professional designers. — [Fixation or Inspiration (review)](https://www.academia.edu/104142029/Fixation_or_Inspiration_Creative_Problem_Solving_in_Design); [Cambridge, fMRI and design fixation](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2DD81FEE8ED682F6DFF415BF2948EFA6/S2053470119000210a.pdf/using-fmri-to-deepen-our-understanding-of-design-fixation.pdf)
- **Parallel prototyping.** Dow, Glassco, Kass, Schwarz, Schwartz and Klemmer (ACM TOCHI 17(4), 2010) ran a 33-participant experiment. Participants who built prototypes in parallel produced better results (ad click-through and expert ratings), more divergent ideas, more positive responses to critique, and larger gains in self-efficacy than serial refiners. — [Paper PDF](https://hci.stanford.edu/publications/2010/parallel-prototyping/ParallelPrototyping2010-submitted.pdf); [UCSD ProtoLab summary](https://protolab.ucsd.edu/?p=3561)
  - *Caveat:* Murphy et al. (2022) found inconclusive results for parallel versus iterative physical prototyping in engineering. — [Murphy et al. 2022](https://edrl.engr.wisc.edu/wp-content/uploads/sites/142/2022/02/Murphy2022_Article_ComparingParallelAndIterativeP.pdf)
- **Designer heuristic for a system's idea yield.** Traynor: "One heuristic of a good puzzle system: Number of puzzles you can make in it." — [Traynor GDC 2024](https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Traynor_Patrick_SystemCentricPuzzle.pdf)
- **Respawn's no-attachment rule** acts as a social anti-fixation device: "Don't get attached to this, because it might go nowhere." — [Game Developer](https://www.gamedeveloper.com/design/understanding-i-titanfall-2-i-s-action-block-level-prototyping-process)

### Inferences (with "how an AI agent would apply this")
- **Anti-fixation ordering.** Generate your own seeds *before* looking at reference levels. If a reference must be used, name its features and forbid copying more than one of them.
  - *Agent:* do the ideation step first, and do the reference/genre-guide lookup after the shortlist exists.
- **Parallel, not serial.** Draft 3 or more structurally different level concepts to the same brief, critique all of them side by side, then merge or choose. Don't polish the first idea.
- **Mechanic × context × twist matrix.** This synthesises Traynor's pair enumeration, Wonder's "different lens" contributions and Tezuka's reframing.
  - Rows are verbs and elements, columns are settings or lenses (rhythm, physics, recursion, scale, time, social or co-op), and each cell gets a "what if the space did it instead of the player" twist.
  - *Agent:* fill at least 12 cells, mark surprising-but-lawful ones, and prototype the top 3.
- **Verb mutation operators.** These operators are my generalisation, not a sourced studio method:
  - Traynor's natural extensions (weighted, shielded, sticky).
  - Wonder's "take it to the extreme".
  - Wonder's "move the world instead of the player".
  - Teikari's "most obvious level first, then variants from alternate solutions".
- **Selection rubric** combining the cut criteria above. Keep a level idea only if it:
  - (a) is not "no different from previous games" (Tezuka);
  - (b) has an insight that cannot be bypassed (Teikari);
  - (c) doesn't rely on an overly specific setup (Teikari);
  - (d) keeps the trusted core rules intact (Sato);
  - (e) can be reduced to a minimal "showing" version (Traynor).

### Gaps
- I did not find studies specific to games on whether quantity improves ideation quality. The evidence here is general design research (Jansson and Smith; Dow et al.).
- I did not research primary sources for "find the fun", "follow the material", or SCAMPER being used by named game studios. Those terms are left unsourced.
- Kishotenketsu was skipped because the skill already cites it.
