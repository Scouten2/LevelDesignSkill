# Surprise, "aha" insight, set pieces and emergent play that stays readable

Research notes, gathered 2026-12-13. Sourcing conventions:
- Quotes in "double quotes" are exact text I read on the cited page. Some came back through a fetch tool that summarises pages, so check the wording against the page before publishing it verbatim.
- Items tagged **(snippet)** come from search-result summaries, not a full-page read. Treat them as lower confidence.
- Items tagged **(secondary)** are journalist or analyst framing, not designer testimony.
- Sources that failed to load were the PC Gamer Sapienza feature (body truncated), the Thumbsticks BotW GDC report (bot wall) and Traynor's GDC 2024 slides (the PDF is images only). The claims those sources would have backed are listed under Gaps.

## (a) Puzzle insight / "aha" design

### Takeaway
An "aha" comes from a *representational change*. The player's first model of the puzzle is wrong and gets them stuck. Persistent failure then makes them drop a self-imposed constraint or break a perceptual chunk apart. Designers build this on purpose: pick the single interaction the solution must require, make the obvious wrong model feel plausible, and remove every alternative route (bypasses, extra pieces) so the insight is the only way through.

### Cited Findings
**Cognitive science of insight**
- Knoblich, Ohlsson, Haider & Rhenius (1999) tested two mechanisms of representational change, "relaxing constraints on the solution and decomposing perceptual chunks", using matchstick arithmetic problems. — [Knoblich et al. 1999, JEP:LMC 25, 1534–1555 (PDF)](https://www.kognition.uni-koeln.de/literature/Knoblich_etal_1999.pdf); [CEU record](https://research.ceu.edu/en/publications/constraint-relaxation-and-chunk-decomposition-in-insight-problem-/) **(snippet)**
- The authors state: "We do not claim that constraint relaxation is deliberate or voluntary." Expanding the set of options the solver considers is what drives it. — [Knoblich et al. 1999 PDF](https://www.kognition.uni-koeln.de/literature/Knoblich_etal_1999.pdf) **(snippet)**
- Two later findings:
  - A later review describes constraint relaxation as "one of the mind's responses to persistent failure". Narrow-scope constraints are easier to relax than wide-scope ones.
  - Chunk decomposition is also triggered by persistent failure. Problems that needed a *tight* chunk broken apart were solved less often than ones that needed a *loose* chunk broken.
  - Source: [Knoblich et al. / follow-up, Springer PDF](https://link.springer.com/content/pdf/10.3758/BF03195762.pdf) **(snippet)**
- Knoblich, Ohlsson & Raney (2001, eye-tracking): "The representational change theory of insight claims that insight problems cause impasses because they mislead problem solvers into constructing inappropriate initial representations." Eye-movement data supported this account over the alternatives they tested. — [Springer PDF](https://link.springer.com/content/pdf/10.3758/BF03195762.pdf) **(snippet)**
- Kaplan & Simon (1990) proposed a rival representational-change account. Thevenot & Oakhill (2008) found that constraint relaxation and chunk decomposition also apply to ordinary incremental problems. — [eScholarship](https://escholarship.org/content/qt8m02w9c6/qt8m02w9c6.pdf?t=sgo4zw) **(snippet)**

**Jonathan Blow and Marc ten Bosch: "Designing to Reveal the Nature of the Universe" (IndieCade 2011)**
- Blow advised designers to create a situation, "examine what the 'truth' of the situation is and use that", "because the truth is valuable." — [Game Developer, IndieCade report](https://gamedeveloper.com/design/indiecade-inside-jonathan-blow-s-puzzle-design-process)
- On surprise, Blow said: "Surprise is sort of the same thing as the information content of a message." He called surprise that "still works within the game's systems" "very valuable." — [Game Developer](https://gamedeveloper.com/design/indiecade-inside-jonathan-blow-s-puzzle-design-process)
- Blow also said: "I will get rid of fun if it means I can get at something deeper or more complete." The article adds that the puzzle design "came from exploration, not from a top-down decision." — [Game Developer](https://gamedeveloper.com/design/indiecade-inside-jonathan-blow-s-puzzle-design-process)
- The report quotes nothing from ten Bosch beyond naming him as co-presenter. His blog says he discussed Miegakure's design philosophy in the talk. — [marctenbosch.com](https://marctenbosch.com/news/?p=181)
- Game Maker's Toolkit frames Blow's view this way: "a puzzle is never just a puzzle - it's a communication from the designer to the player about the game's universe" **(secondary)**. — [GMTK video notes](https://dandylyons.github.io/notes/Clippings/How-Jonathan-Blow-Designs-a-Puzzle)

**Alan Hazelden (Draknek): A Monster's Expedition**
- "the starting point is choosing a single interaction, or chain of interactions, that I want you to have to do". He then closes every alternative ("essentially it's a game of whack a mole"): "if it's possible to bypass the intended solution then I'll iterate to prevent that being possible." — [Game Developer](https://www.gamedeveloper.com/game-platforms/the-relaxing-open-world-puzzle-design-of-i-a-monster-s-expedition-i-)
- Deliberate misdirection: he describes a puzzle that "makes you think you have to leave by getting a log to a particular place". The intended realisation is "that the only way to get that log there would be to push it upwards from the raft." — [Game Developer](https://www.gamedeveloper.com/game-platforms/the-relaxing-open-world-puzzle-design-of-i-a-monster-s-expedition-i-)
- Recycling exploits: "an unintended solution I found was interesting enough in its own right to be made into its own puzzle." — [Game Developer](https://www.gamedeveloper.com/game-platforms/the-relaxing-open-world-puzzle-design-of-i-a-monster-s-expedition-i-)
- In an open-world puzzle game, layout is part of puzzle design. "the position of islands relative to one another is very important." "Putting two puzzles too close together might break them or be misleading about where you're trying to go." — [Game Developer](https://www.gamedeveloper.com/game-platforms/the-relaxing-open-world-puzzle-design-of-i-a-monster-s-expedition-i-)
- Hazelden on the key skill: improving "my ability to have a mental model of player understanding". — [TouchArcade interview](https://toucharcade.com/2024/07/19/draknek-interview-lok-digital-thinky-puzzle-games-sokobond-express-mobile-steam-deck-apple-arcade) **(snippet)**

**Patrick Traynor: Patrick's Parabox**
- Traynor's stated principles: let the system behave naturally, avoid artificial simplifications, and prefer the behaviour that yields more interesting puzzles. He credits Blow's "Truth in Game Design" as a major influence. — [Game Developer, Road to the IGF](https://www.gamedeveloper.com/disciplines/road-to-the-igf-patrick-traynor-s-i-patrick-s-parabox-i-) **(snippet)**
- His GDC 2024 talk "System-Centric Puzzle Design" covers finding puzzle ideas, iterating on mechanics, and smoothing the learning curve by playtesting with video and narration. — [GDC Vault slides](https://media.gdcvault.com/gdc2024/Slides/GDC+slide+presentations/Traynor_Patrick_SystemCentricPuzzle.pdf) **(snippet; the slides are images I could not read)**

**Valve: Portal and Half-Life 2**
- The Portal team called playtesting early and often a core philosophy. — [GDC 2008 Portal postmortem (Valve PDF)](https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_PortalPostMortem.pdf) **(snippet)**
- Portal playtests showed players liked hearing GLaDOS but did not want to listen to her while actively solving. This is a "remove noise during thinking" lesson. — [PC Gamer interview](https://www.pcgamer.com/interview-valve-on-their-insane-portal-2-ideas/2) **(snippet)**
- Portal 2 chambers "begin their life on a whiteboard" and are checked for holes before they are built. — [Game Informer, Making a Test Chamber](https://gameinformer.com/b/features/archive/2010/03/17/thinking-with-portals-making-a-test-chamber) **(snippet)**
- Half-Life 2 commentary, Eric Smith: "Often, simpler mechanics encountered earlier in the game are pulled from more complex ones as a form of training." — [Combine OverWiki HL2 commentary transcript](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Eric Smith again: "While teaching players to move objects, we also taught them to stack physics objects to escape a space." — [same](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Dave Riller warns that the "aha" can fail to land: "even after solving the puzzle, some players didn't realize that the gates were now open". — [same](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)

### Inferences
Each technique below ends with a line on how an AI agent would apply it.
1. **Design the wrong first model on purpose (impasse by design).** Following Knoblich and Ohlsson, write down the *inappropriate initial representation* a player will form, such as "the log must be pushed from the land side". Make it plausible and make it nearly work.
   - *Agent applies:* for each puzzle, record in the spec the `wrong_model`, the `constraint_to_relax` or `chunk_to_decompose`, and the `true_insight`. Reject puzzles with no wrong model (too easy) or with more than one unrelated insight (muddled).
2. **The "red herring the player brings."** The strongest misdirection is an assumption the player already holds from earlier levels or real life, not an object the designer planted. Insight research shows narrow assumptions are easier to drop than broad ones, and tight perceptual chunks are harder to break.
   - *Agent applies:* place the insight one step outside a rule the game has reinforced in the previous 2–3 puzzles. Avoid requiring the player to break a deeply ingrained, wide-scope assumption without a hint level first.
3. **One required interaction, then whack-a-mole the bypasses (Hazelden).**
   - *Agent applies:* state the single required interaction first. Then run a solver or checker for alternative solutions, and add walls or remove pieces until every solution uses that interaction. Log each interesting bypass as a seed for a new puzzle instead of throwing it away.
4. **"Almost works" wrong paths.** Persistent failure is what triggers constraint relaxation, so a wrong path that gets 80% of the way there is valuable: the player tests the wrong model and feels it break. A wrong path that fails instantly teaches nothing.
   - *Agent applies:* make sure the most obvious first attempt advances visibly before it fails on the one element that needs the insight.
5. **Minimal puzzles and system truth (Blow, Traynor).** Derive puzzles from consequences the mechanic already implies, not from added rules. Strip every element that does not take part in the insight.
   - *Agent applies:* for each object in a puzzle, ask "does removing it change the solution?" If not, remove it unless it is the intended decoy.
6. **Confirm the aha visibly.** HL2 playtesters solved puzzles without noticing the gate had opened. Silence the narrator during thinking (Portal).
   - *Agent applies:* pair every solution state with a loud, unmistakable change: sound, motion, light, and a newly open path in view. Keep VO and tutorial text out of active puzzle time.
7. **Spread puzzles apart in hub or open layouts.**
   - *Agent applies:* keep puzzle footprints separate enough that pieces of one cannot be used in another, or that a neighbour cannot mislead about the exit, unless that cross-talk is the designed puzzle.

### Gaps
- I did not find primary text from ten Bosch, Thekla or Teikari on misdirection, or an exact Blow quote on "red herrings" or minimal puzzles. The Witness and Braid commentary would need the GDC Vault "Truth in Game Design" recording.
- I could not read Traynor's GDC 2024 slide text (the slides are images). The Parabox design-notes specifics are unverified.
- I found no source on how Portal 2 chambers were designed around "aha". That needs the GDC 2012 Portal 2 talk (Faliszek/Wolpaw).
- I could not reach the full text of Knoblich et al. Several of the quotes above are from search snippets, so check them against the PDF.
- I found no Draknek design talk specifically on "aha" for A Monster's Expedition.

## (b) Memorable set pieces and signature moments

### Takeaway
The levels people remember usually do one of these: change the player's relationship to the space with a single transforming mechanic (time-swap, rotating rooms, a gravity gun in a trap town), use it intensely in a bounded mission and then take it away, promise a threat early and pay it off later, or break sharply from the surrounding tone. Readability survives because the transformation keeps a stable mental map: aligned geometry, rooms with real-world functions, a visible "backstage".

### Cited Findings
**Titanfall 2: "Effect and Cause" (Jake Keating, Respawn)**
- Mechanic: the player swaps between a ruined present and an intact past at the press of a button. On the two-layer layout, Keating said: "The past is on the top and the present is on the bottom". "I just teleport you the exact distance to the other level." "[W]hat I'm essentially doing is making sure that those two levels line up perfectly." — [Vice/Waypoint](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- Use once and withdraw: "Having it for that one mission," "we take it away and leave you wanting more." "It sorta ends up solving itself by being in a small, discrete mission like that." — [Vice/Waypoint](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- Playtesting: designers felt the urge to "overcompensate and handhold him like crazy", but testers "end up figuring it out pretty quick intuitively". — [Vice/Waypoint](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- The level went through at least two major revisions and needed more people and time than other levels. — [Vice](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2); [Game Developer](https://gamedeveloper.com/design/the-idea-for-i-titanfall-2-i-s-most-iconic-level-predates-the-series-itself) **(snippet)**
- Origin accounts conflict: Wikipedia and its mirrors give different inspirations. — [Wikipedia](https://en.wikipedia.org/wiki/Effect_and_Cause) **(snippet)**

**Dishonored 2: Clockwork Mansion (Arkane: Dana Nightingale (LD), David Di Giacomo (level architect), Christophe Carrier (LD director))**
- Carrier: "In this level, the player is put in a situation where their orientation is changing constantly." — [Game Developer deep dive](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Readability under transformation, from Carrier:
  - "it was extremely important to let the player be able to construct a mental picture of the house"
  - "Rooms also had to have specific functions that the player could relate to from their real-world perspective"
  - "We tried to avoid long and tight passages that go in and around the walls"
  - Source: [Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Backstage layer: "Players can also go backstage, a bit like in the Portal series". "Every backstage area had to be, as much as possible, visually connected to the big areas of the building". — [Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Scope was cut down from the pitch: "I remember that the team was skeptical." "The original idea was reduced to some walls rotations, secret doors and appearing furniture." — [Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Di Giacomo cited Bob Potts' kinetic sculptures, where one movement source drives the whole piece, as a main inspiration. — [HyperX blog](https://blog.hyperx.com/article/12251/deathloops-campaign-director-reveals-prototypes-for-dishonored-2s-clockwork-mansion-level) **(snippet)**
- The owner is "a cynical and psychopathic inventor that likes to show off" (Carrier), so the transforming space expresses character. — [Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)

**Half-Life 2: Ravenholm, the Strider, and set-up and payoff**
- Dario Casali: "[Ravenholm] was a totally different environment from what the player had been in until that point". — [inkl / Ravenholm feature](https://inkl.com/news/we-don-t-go-to-ravenholm-the-story-behind-half-life-2-s-most-iconic-level) **(snippet)**
- Ravenholm's early file names were "Traptown" or "phystown". Critics praised its "unexpected usage of objects", and gravity-gun objects become weapons. — [Wikipedia: Ravenholm](https://en.wikipedia.org/wiki/Ravenholm) **(snippet)**
- Ammunition scarcity pushes the level into horror **(secondary)**. — [Den of Geek](https://www.denofgeek.com/us/games/half-life/283709/half-life-2-ravenholm-horror-level) **(snippet)**
- Ted Backman: "When the gravity gun was first prototyped, we planned to give it to the player midway through the game." — [HL2 commentary transcript](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Doug Wood (Strider glimpse): "This simple moment is a promise that you'll encounter this enormous thing later in the game." — [HL2 commentary](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Jeff Lane (airboat change-up): "a lot of testers still thought it was invincible". This is a reminder that a role reversal has to be signposted. — [HL2 commentary](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)

### Inferences
Each technique below ends with a line on how an AI agent would apply it.
1. **One mechanic that transforms the space, confined to one level.** Effect and Cause and the Clockwork Mansion each own one transformation and exhaust it in a bounded mission.
   - *Agent applies:* for a signature level, pick one transform verb (swap layer, rotate room, flood, invert gravity) used nowhere else. Plan its full teach→develop→twist→finale arc inside that level, then retire it.
2. **Keep an invariant map under transformation.**
   - *Agent applies:* when the space changes, keep at least one stable reference: aligned coordinates across states (Keating's "line up perfectly"), rooms with recognisable functions (Carrier), or a backstage with sightlines back into the main rooms. Run reachability checks on *every* state of the level, not only the default one.
3. **Promise, then pay off.** A distant glimpse of the threat (the Strider) or a mechanic seen early creates anticipation for the later set piece.
   - *Agent applies:* in the beat chart, pair every set-piece beat with an earlier "promise" beat at least one section ahead: a view, a sound, a corpse, a toy-sized version.
4. **Tonal or tool break as signature.** Ravenholm withdraws conventional ammo and hands the player a physics weapon in a trap town, which turns the toolset into the set piece.
   - *Agent applies:* to make a level memorable, change the player's verb economy (remove one resource, empower one tool) and build the environment around the new economy (sawblades, traps, explosive barrels).
5. **Level as one big machine with a single power source (Potts inspiration).**
   - *Agent applies:* design a central lever or state that visibly reconfigures many rooms at once. Show its effect from a vantage point the first time it is used.
6. **Under-handhold, then verify.** Keating found that playtesters figured out the time swap quickly.
   - *Agent applies:* start with minimal tutorial text for an intuitive transformation. Add guidance only where tests show stalls.

### Gaps
- I found no primary sources for Halo's Silent Cartographer, Uncharted 2's train, Portal's escape, Super Mario Galaxy, It Takes Two, Celeste's Summit, Outer Wilds, Anor Londo or Blighttown, RE2's police station, Doom arenas, Inside/Limbo or Astro Bot. They were out of the time and tool budget, and the report writer should not invent examples for them.
- I did not read the GMTK "On the Level" Clockwork Mansion transcript; [Amara](https://amara.org/en-gb/videos/8kOc7WE9SBFI) may hold it.
- I found no dedicated Ravenholm commentary node in the part of the transcript I read (the first ~100k characters).

## (c) Emergent / systemic play spaces

### Takeaway
Systemic spaces get their many solutions from rules that act on each other, not only on the player: BotW's "multiplicative" physics and chemistry. Hitman levels pack interconnections into the space ("Swiss Cheese") and layer NPC routines onto it. Readability comes from rules that are consistent and intuitive (fire burns grass, metal conducts) and from plausible real-world spaces.

### Cited Findings
- BotW (GDC 2017, Fujibayashi, Dohta): the team coined "multiplicative gameplay": physics and chemistry allow intuitive and seemingly endless solutions, such as fanning a bomb or felling a tree to bridge a gap. — [Engadget](https://www.engadget.com/2017/03/12/breath-of-the-wild-gdc-talk/) **(snippet)**; [Game Developer](https://gamedeveloper.com/design/video-designing-i-zelda-breath-of-the-wild-i-s-unconventional-mechanics) **(snippet)**
- Fujibayashi contrasted multiplicative with additive design: objects respond to the player's actions *and to each other*. — [Zelda Universe](https://zeldauniverse.net/features/ocarinas-image-freedom-in-breath-of-the-wild/) **(secondary, snippet)**
- Dohta: if a physics engine is "a rule-based movement calculator", the chemistry engine is "a rule-based state calculator" acting on elements such as fire, ice and wind. — [Thumbsticks GDC report](https://www.thumbsticks.com/gdc-17-breath-of-the-wild-science-lies) **(snippet; the page itself was bot-walled)**. One secondary source counts five elements (fire, water, ice, wind, electricity), but I did not verify that against the talk.
- Hitman, Sapienza: creative director Christian Elverdam called Sapienza the pinnacle of "Swiss Cheese design", a volume of content filled with connections. — [PC Gamer, making of Sapienza](https://www.pcgamer.com/the-making-of-sapienza-hitmans-best-level) **(snippet; the full page did not load)**
- The brief was just "Coastal Town". Lead LD Torbjørn Christensen: "This was the only direction we got… So we really had a lot of freedom to be creative." — [PC Gamer](https://www.pcgamer.com/the-making-of-sapienza-hitmans-best-level) **(snippet)**
- Level designer Mette Podenphant Andersen said reviews of Sapienza focused on the place, not the mission: "It was all about walking around this beautiful village full of characters and places to visit." — [PC Gamer](https://www.pcgamer.com/the-making-of-sapienza-hitmans-best-level) **(snippet)**
- Hitman tells stories in layers: the objective and physical setting first, then how NPCs interact with that setting **(secondary)**. — [Vice](https://www.vice.com/en/article/how-hitman-uses-thoughtful-level-design-to-tell-stories) **(snippet)**
- Arkane's plausibility test (Carrier): "I hate to use the term realism, but we look at every place to see if it's plausible". — [GamesRadar](https://www.gamesradar.com/dishonored-2s-level-designer-explains-how-to-build-the-perfect-level/) **(snippet)**
- Carrier: "The number of player types and playstyles we have to think about in level design is pretty big." — [Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Half-Life 2 commentary, Brian Jacobson on an emergent playground: "However, you can still just walk right up the front." The obvious route stays valid alongside the creative ones. — [HL2 commentary](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Hazelden's opposite stance: in a pure insight puzzle, bypasses are removed. In BotW-style systemic play, alternative solutions are the goal. — [Game Developer](https://www.gamedeveloper.com/game-platforms/the-relaxing-open-world-puzzle-design-of-i-a-monster-s-expedition-i-)

### Inferences
Each technique below ends with a line on how an AI agent would apply it.
1. **Decide per space: insight puzzle (one solution) or systemic challenge (many).** Mixing the two confuses both designer and player.
   - *Agent applies:* tag each challenge `convergent` or `divergent`. Convergent ones get bypass-hunting (part a). Divergent ones get a minimum of three verified approaches using different systems, plus the plain "walk up the front" option.
2. **Rule × rule, not rule × player.** Build interactions between level objects (fire spreads to grass, wind pushes fire, metal conducts) so that solutions multiply.
   - *Agent applies:* write an interaction matrix of elements against materials. For each challenge, check that at least two matrix cells can resolve it, and place the needed materials in sight.
3. **Affordance density in a plausible space ("Swiss Cheese").**
   - *Agent applies:* give each target area several entry vectors (door, window, roof, vent, disguise or social route). Justify each by the building's real-world function so it reads as plausible (Carrier), not as an obvious "designer hole".
4. **NPC routines as a second layer.**
   - *Agent applies:* after the geometry, script NPC schedules that take the target through the space. Each schedule point that touches an environmental hazard or system is a candidate "opportunity".

### Gaps
- I found no primary text on Hitman "opportunities" or "mission stories" (PC Gamer and RPS interviews did not load). Immersive-sim "systemic affordance density" phrasing from Looking Glass or Arkane GDC talks was not found. I found nothing primary on TotK's Ultrahand or Fuse level design.

## (d) Balancing novelty with readability

### Takeaway
Novelty reads well when it is anchored: a level must still work as a normal level (Mario Wonder courses are built to play with and without the Wonder effect), the twist must obey the game's own systems (Blow), safety nets and optional difficulty soften the shock, and playtests decide how much signposting is needed.

### Cited Findings
- Super Mario Bros. Wonder: Tezuka asked for a game full of hidden surprises. Mouri said every main course had to work both as a normal course and with the Wonder effect, and Tezuka wanted a unique Wonder for each course despite the extra level-design work. — [Nintendo Ask the Developer](https://www.nintendo.com/th/interview/aqmx/index.html) **(snippet)**; [GameSpot](https://www.GameSpot.com/articles/super-mario-bros-wonder-devs-on-breaking-the-rules-of-mario-to-inspire-new-ideas/1100-6517696/) **(snippet)**; [Inverse](https://www.inverse.com/gaming/super-mario-bros-wonder-interview) **(snippet)**
- Wonder ideas came from outside level design. Kondo: "we tested it out by having Piranha Plants come out of their pipes in sync with the music". Sato: "there were times when a new Wonder gameplay element was born from sound." — [Nintendo Ask the Developer, part 3](https://www.nintendo.com/th/interview/aqmx/03.html)
- Safety and choice around difficulty:
  - Hayashida: "players who want a challenge can start with a difficult course, and beginners can start with an easier one."
  - Hayashida: "Each course has its difficulty indicated too".
  - Tezuka: "we hadn't realized you'd feel discouraged from continuing the game if it felt too difficult."
  - Tezuka: "players can conquer the game with their ideas and use their heads, not just their skills".
  - Source: [Nintendo, part 3](https://www.nintendo.com/th/interview/aqmx/03.html)
- Hayashida mentioned over 2,000 sticky notes of ideas. — [Nintendo US, Ask the Developer Vol. 11 pt 1](https://nintendo.com/us/whatsnew/ask-the-developer-vol-11-super-mario-bros-wonder-part-1) **(snippet)**
- Blow: valuable surprise "still works within the game's systems". — [Game Developer](https://gamedeveloper.com/design/indiecade-inside-jonathan-blow-s-puzzle-design-process)
- Novelty must be signposted. In HL2 playtests some players missed an opened gate, and others assumed the airboat was still invincible after its change-up (Riller, Lane). — [HL2 commentary](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Teach through the simple form, then combine (Eric Smith): "simpler mechanics … are pulled from more complex ones as a form of training." — [HL2 commentary](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Clockwork Mansion keeps a constantly reorienting space readable through mental-map support, rooms with recognisable functions and backstage sightlines (see section b). — [Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)

### Inferences
Each technique below ends with a line on how an AI agent would apply it.
1. **Baseline-plus-twist levels.** Build the "normal" level so it is complete and fair on its own, then layer the surprise state on top. Test both.
   - *Agent applies:* produce two layouts (or state flags) per signature level and run the reachability or checker scripts on each separately.
2. **Surprise must be lawful.** A twist should be a consequence of established rules that the player had not yet seen, not a new arbitrary rule. This connects to "information content" (Blow).
   - *Agent applies:* for every surprise beat, cite the earlier beat whose rule makes it possible. If there is none, add a setup beat or cut the surprise.
3. **Signal every state change.** Novel or reversed states, such as an invincible vehicle becoming vulnerable or a gate opening, need redundant cues.
   - *Agent applies:* attach audio, visual and camera cues to each state flip, and keep the changed element in view.
4. **Optional intensity with labelled difficulty.**
   - *Agent applies:* put the riskiest novelty in optional branches or courses with a visible difficulty marker, and give fallback routes or safety aids for the critical path.
5. **Cross-discipline idea sourcing.**
   - *Agent applies:* when brainstorming a signature twist, generate candidates from non-layout dimensions too (music or rhythm, lighting, narrative, character transformation), then filter them for readability.

### Gaps
- I found no reliable sources on the requested 2023–2026 titles beyond Mario Wonder: TotK, Astro Bot (2024), Animal Well, UFO 50, Lorelei, Blue Prince, Silksong, Split Fiction and Clair Obscur. I found no academic source on "moderate novelty" (for example Berlyne's arousal curve) that was verified in this pass.
- I found no primary Nintendo source for the "introduce a gimmick in a safe place" rule in this pass (the skill already covers Hayashida's kishotenketsu).
