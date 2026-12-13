# Acclaimed level case studies: what separates award-level levels from competent ones

Scope note for the report writer: these notes come from about 22 search and fetch calls. Pages marked **[fetched]** were read in full, through a summarising fetch tool. Items marked **[snippet]** come only from search-result summaries; treat them as leads and check them before quoting. Items marked **[secondary]** are critic, fan or wiki analysis, not developer statements. Quotation marks appear only around text that the fetch tool returned as a quote. Two fetches failed: PC Gamer "The making of Sapienza" returned only page chrome, and blog.hyperx.com (Dana Nightingale's Clockwork Mansion prototype thread) is not reachable from this sandbox. Inkl's Ravenholm story returned HTTP 403.

**Standing warning for the skill:** these levels are worth studying for their *principles*, not their layouts. Each one works because its idea grew out of *that* game's verbs, such as time-shift, Void powers, disguises or the gravity gun. Copying a level's geometry or gimmick into a game without those verbs gives you a pastiche without the payoff. An agent should pull out the structural move ("two overlaid maps toggled at will") and rebuild it from the target game's own mechanics.

## Q1. Case studies: core idea, how it was found, structural pattern, memorability, recipe

### Takeaway
For the best-documented acclaimed levels, the core idea came from a *single designer's personal obsession or fantasy*. That person then proved it out in a cheap, ugly prototype before the team committed. The structural move almost always changes how the player relates to space (two overlaid timelines, a house that rebuilds itself, a dense town you can enter from anywhere). The team then protected that idea through long, costly iteration, often in a level used only once.

### Cited Findings

**1. Titanfall 2, "Effect and Cause" (Respawn, 2016): one mechanic transforms the space**
- Core idea: the player jumps instantly between two timelines of one abandoned science facility. In the engine, the jump teleports the player between two copies of the level, one floating above the other. — [Game Developer [fetched]](https://www.gamedeveloper.com/design/the-idea-for-i-titanfall-2-i-s-most-iconic-level-predates-the-series-itself)
- Lead: senior designer Jake Keating. The idea predates the Titanfall series, and came from the History Channel series *Life After People*. — [VICE/Waypoint [fetched]](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- Proof-of-concept prototype, in Keating's words: "I did some puzzles, did some combat encounters, just to show it had some design legs" … "Then we just played it and had a blast with it. People saw the potential." — [VICE [fetched]](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- On building it: "The past is on the top and the present is on the bottom … and what I'm essentially doing is making sure that those two levels line up perfectly." Placeholder geometry ("placeholder fans that I'd created just out of simple geometry") kept the layouts easy to change. — [VICE [fetched]](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- On teaching: the level "does very little handholding". Keating: "We end up not giving players enough credit; they end up figuring it out pretty quick intuitively". He also described the urge, while watching playtesters struggle, to add tutorials. — [VICE [fetched]](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- On keeping the mechanic fresh with no cooldown: "it sorta ends up solving itself by being in a small, discrete mission like that." — [VICE [fetched]](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- Cost: per the author (not a developer quote), it went through "at least two major revisions" and "took longer than anything else" in the game. Game Developer also says the team spent more time on it than on any other level. — [VICE [fetched]](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2); [Game Developer [fetched]](https://www.gamedeveloper.com/design/the-idea-for-i-titanfall-2-i-s-most-iconic-level-predates-the-series-itself)
- Studio process ("action blocks"): quick, unpolished prototypes built around the game's mechanics, "generally made by one person". Designers got "a few days to a week" each. Vince Zampella: "Take a week, take a few days to make something fun". He said they made "100-plus of them – somewhere between 100 and 200 of them" and culled them, some "terrible", others "amazing … We need to put that in the game." The article does **not** say whether Effect and Cause itself came out of an action block. — [Game Developer [fetched]](https://www.gamedeveloper.com/design/understanding-i-titanfall-2-i-s-action-block-level-prototyping-process)
- Christopher Dionne's GDC 2018 action-blocks talk used "Into the Abyss" as its case study, not Effect and Cause. — [80.lv [snippet]](https://80.lv/articles/gdc18-designing-titanfall-levels-with-action-blocks)

**2. Dishonored 2, "The Clockwork Mansion" (Arkane, 2016): the level is a machine the player can reconfigure**
- Core idea: a "transformer" house, pitched by Level Design Director Christophe Carrier from an 80s/90s pop-culture fantasy, which suited its owner, the inventor Kirin Jindosh. Creative director Harvey Smith liked the pitch. — [Game Developer [fetched]](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Team: level designer Dana Nightingale (layout and beats, through flowcharts and prototypes) and level architect David Di Giacomo (built the mechanisms). Di Giacomo's inspiration was Bob Potts' kinetic sculptures. — [Game Developer [fetched]](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion); GMTK "On the Level" transcript [snippet, secondary host](https://amara.org/en-gb/videos/8kOc7WE9SBFI)
- Prototyping started on the Dishonored 1 engine. Early prototypes ranged from abstract spaces that "did not resemble a house at all" to normal rooms with elevators and secret doors. The team was skeptical. — [Game Developer [fetched]](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Scope was cut to wall rotations, secret doors and furniture that appears on demand. Then Blur's announcement trailer showed the wilder version: "When everybody saw what Blur did it was so good that we had to do it all the way." — [Game Developer [fetched]](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Risks they designed against: (a) the level is used only once, against AAA norms; (b) disorientation, so they avoided long tight passages winding around walls and made the backstage areas *visually connected* to the main rooms; (c) rooms keep real-world functions so players can navigate without markers; (d) AI had to path in both configurations, and while the rooms were moving. — [Game Developer [fetched]](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Spin-off value: the tech was reused for rail carriages, secret doors and Void platforms. Carrier said it touches nearly every map. — [Game Developer [fetched]](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)
- Memorability, in one structural sentence: the player can step *behind* the level (the backstage crawlspaces), which turns a showpiece into a stealth route. Supported by the "backstage visually connected" point above.

**3. Hitman (2016), "Sapienza" (IO Interactive): dense, layered sandbox ("Swiss cheese")**
- Brief: two words, "Coastal Town". Lead level designer Torbjørn Christensen: this was the only direction they got, which gave freedom. Research was YouTube and Google Street View of Vernazza and similar towns ("We never went to Italy"). — [Wikipedia [fetched, secondary]](https://en.wikipedia.org/wiki/Sapienza_(Hitman)), citing [PCGamesN](https://www.pcgamesn.com/hitman/hitman-hokkaido-sapienza-design-interview)
- Creative director Christian Elverdam called Sapienza the pinnacle of "Swiss cheese design". Walls wrap like "spirals" or a "snail house", so the level feels bigger than its footprint, players never get lost, and there are no dead ends. — [Wikipedia [fetched, secondary]](https://en.wikipedia.org/wiki/Sapienza_(Hitman)), citing [Rock Paper Shotgun](https://www.rockpapershotgun.com/2017/03/24/how-hitmans-hokkaido-level-was-made); see also [80.lv "snail structure" [snippet, secondary]](https://80.lv/articles/the-snail-structure-of-hitmans-levels)
- Opportunities are story-driven threads, such as impersonating Dr. Oscar Lafayette or Sal Falcone, that give guided routes to targets inside an open space. — [Wikipedia [fetched]](https://en.wikipedia.org/wiki/Sapienza_(Hitman)), citing [Game Developer](https://www.gamedeveloper.com/design/mapping-out-the-subtle-social-cues-throughout-i-hitman-i-s-level-design)
- Playtesting tightened loops: Francesca De Santis's long walks between church and cave were cut, and both targets' routines were confined to the mansion. — [Wikipedia [fetched]](https://en.wikipedia.org/wiki/Sapienza_(Hitman))
- Contrast: Paris was a night-time gala, Sapienza a relaxed daytime town, chosen deliberately; the two were built in parallel. — [Wikipedia [fetched]](https://en.wikipedia.org/wiki/Sapienza_(Hitman))
- Later IOI GDC follow-up, by level designer Andersen: "Instead of how do you make an awesome level, I wanted to find how do you design everyday life?" — [Game Developer [snippet]](https://gamedeveloper.com/design/mapping-out-the-subtle-social-cues-throughout-i-hitman-i-s-level-design)
- Reception: PC Gamer's Samuel Roberts called it the "true rebirth of Hitman". Kotaku and TechRadar ranked it the best mission of the trilogy. Counterpoint: Game Informer said "bigger isn't necessarily better". — [Wikipedia [fetched]](https://en.wikipedia.org/wiki/Sapienza_(Hitman))

**4. Half-Life 2, "We Don't Go To Ravenholm" (Valve, 2004): showcase a new tool by changing genre**
- Early builds were called "Traptown"/"phystown", after its booby traps. It has been compared to Thief's "Sealed Section" (critic/fan claim). — [Wikipedia [snippet]](https://en.wikipedia.org/wiki/Ravenholm)
- Level designer Dario Casali described it as a totally different environment from anything before it. Per Wikipedia, the level was moved out of its intended sequence so the player could use saw blades and flammable canisters, that is, the gravity gun, against enemies. — [Wikipedia [snippet]](https://en.wikipedia.org/wiki/Ravenholm)
- Critics read it as an extended, seamless gravity-gun tutorial that makes the rest of the arsenal feel obsolete. — [Den of Geek [snippet, secondary]](https://www.denofgeek.com/games/half-life-2-ravenholm-horror-level/)

**5. Halo: Combat Evolved, "The Silent Cartographer" (Bungie, 2001): open-feeling objective hunt on a bounded island**
- Art director Marcus Lehto said Halo was first meant to be open world: "Closest we got was The Silent Cartographer." — [NME [snippet]](https://www.nme.com/news/halo-combat-evolved-was-originally-going-to-be-an-open-world-game-3129606)
- Per Wikipedia, *The Art of Halo* says the level was used to test lighting, visibility, objects and effects during development. — [Wikipedia [snippet]](https://en.wikipedia.org/wiki/The_Silent_Cartographer)
- Counter-reading: one critic argues it only *feels* open. Apart from skipping the first section, the sequence of events is strict. — [PC Gamer [snippet, secondary]](https://www.pcgamer.com/uk/halo-infinite-is-not-the-silent-cartographer)
- Jaime Griesemer, who worked on its layout, criticised changes in the 2025/26 *Halo: Campaign Evolved* remake demo. Halo Infinite's team cited the level as its reference point. — [GamingBolt [snippet]](https://gamingbolt.com/halo-campaign-evolveds-changes-criticized-by-original-level-designer); [Halo Waypoint [snippet]](https://www.halowaypoint.com/news/inside-infinite-february-2021)

**6. Counter-Strike, "de_dust2" (Dave Johnston, 2001): multiplayer canon through simplicity**
- Goal, from Johnston's own write-up: "Dust-ish, without being Dust" while "maintaining the balance and pace of the original". He saw simplicity and concise connectivity as the key ingredients. — [johnsto.co.uk [fetched, primary]](https://www.johnsto.co.uk/design/making-dust2)
- Structure: Dust was "little more than a figure-of-eight" with extra arms and legs. Arches create "tight choke-points between objectives" and block unwanted lines of sight. Roads act as "arteries" from the spawns to the objectives. The map needed both a close-quarters area and a long-range AWP area. — [johnsto.co.uk [fetched]](https://www.johnsto.co.uk/design/making-dust2)
- Process: careful paper design first, which was unusual for him, then about "a couple of days" to build it. The alpha matched the paper but "lacked any character", and the second bomb site "clearly needed something more". Fixes: a raised platform and crates to "break the space up", and a risky wall hole linking B to the A junction that "'felt' right". He kept the sun identical to keep the Dust identity. Gearbox's Brian Martel suggested the bomb-site arrows. — [johnsto.co.uk [fetched]](https://www.johnsto.co.uk/design/making-dust2)
- He first called it "Dust 3" because he didn't think it a worthy successor. After release the layout received no further changes. — [johnsto.co.uk [fetched]](https://www.johnsto.co.uk/design/making-dust2); [Wikipedia [snippet]](https://en.wikipedia.org/wiki/Dust_II)

**7. Celeste, Chapter 9 "Farewell" (Extremely OK Games, 2019): a mechanic chapter that grew into an emotional crescendo**
- The original plan was to "make just 30-50 new screens of super-difficult junk". It grew because "it just wouldn't feel whole unless it took Madeline somewhere new narratively". — [EXOK dev blog [fetched, primary]](https://exok.com/posts/2019-11-25-chapter-9-design/)
- Inspiration: "A big inspiration, which stayed with us the whole way through, was the Special Zone from Super Mario World", plus the idea of Madeline "going beyond the natural bounds of the chapter, into a glitchy area where she shouldn't be." — [EXOK [fetched]](https://exok.com/posts/2019-11-25-chapter-9-design/)
- New mechanics (jellyfish, puffer fish) were prototyped alongside the themes of grief and letting go, and "lent themselves well to adding easier stages". A heart gate splits the difficulty spike. The final screen is "the longest sequence of challenges in the game without a checkpoint". The team "went way over-schedule". — [EXOK [fetched]](https://exok.com/posts/2019-11-25-chapter-9-design/)
- General Celeste pattern: each chapter introduces mechanics gradually and ends on a climactic combination of them. Thorson's GDC 2017 "Level Design Workshop: Designing Celeste" covers iterating to give several options per section. — [Medium [snippet, secondary]](https://medium.com/swlh/how-to-design-breathtaking-2d-platformer-levels-e8a261cdac93)

**8. Super Mario 3D Land / 3D World (Nintendo EAD Tokyo): one gimmick per course, run through kishōtenketsu**
- Director Koichi Hayashida said 3D Land's level structure is based on the four-act kishōtenketsu structure (introduction, development, twist, conclusion). Per Kotaku, GMTK's video uses "Cakewalk Flip" to show one mechanic introduced and tweaked over four steps in a single course. — [Kotaku [snippet, secondary]](https://kotaku.com/1691977047); [MCV/GMTK [snippet, secondary]](https://www.mcvuk.com/development/video-nintendos-level-design-secrets-in-four-steps); producer interviews at [Iwata Asks: Super Mario 3D World [not fetched]](https://iwataasks.nintendo.com/interviews/wiiu/super-mario-3d-world/0/0)

**9. Doom (2016) arenas (id Software): level geometry built to force a combat philosophy**
- GDC 2018 talk "Embracing Push Forward Combat in DOOM" by Kurt Loudy and Jake Campbell (id). The vault page is members-only and was not read. Per the snippet summaries, the philosophy was to never disengage, rejecting cover-based play. — [GDC Vault [snippet]](https://gdcvault.com/play/1024940/Embracing-Push-Forward-Combat-in)
- Hugo Martin on the feedback loop: "We got criticized that [Doom 2016] was just too many arenas and hallways". Doom Eternal added combat in the connecting spaces. — [Shacknews [snippet]](https://shacknews.com/article/116635/hell-razer-the-making-of-doom-eternal?page=6)

**10. Dark Souls, Undead Burg to Firelink loop (FromSoftware, 2011): the world reveals it is a loop**
- With no early fast travel, shortcut after shortcut unlocks back to Firelink Shrine (critic/fan description). — [TheGamer [snippet, secondary]](https://www.thegamer.com/dark-souls-1-fromsoftwares-magnum-opus-of-interconnected-level-design/)
- A Miyazaki line attributed to the *Design Works* interview: "By having seamless world design, I admit it was difficult to establish game design." It reached me only via a fan-wiki snippet; check it against the book before using it. — [Fextralife [snippet, low reliability]](https://darksouls.wiki.fextralife.com/Dark+Souls+1+-+Design+Works+Interview)

### Inferences
Generalised recipes, each with an application line for an agent. These are my generalisations from the findings above.

1. **Effect and Cause → "Twin-state space."** Build one layout in two states, A and B, and let the player toggle between them instantly. Each state solves the other's problems (a blocked path in A is open in B; an enemy in A is absent in B). Teach it with almost no text, keep the mission short so the gimmick never goes stale, then retire it.
   *Agent application:* when a game has (or could have) a binary state verb, block out both states on aligned grids first, then run a reachability check per state plus the toggle edges. Write down which beats need the toggle and make sure each one is solvable.
2. **Clockwork Mansion → "The level is a machine; let the player get backstage."** Give the space moving parts the player can operate *and* a hidden service layer behind them. Counter disorientation with rooms that have recognisable real-world functions and sightlines from backstage into frontstage.
   *Agent application:* model each reconfigurable room as a state machine. Verify navigation and AI pathing in every configuration *and* mid-transition. Add a "you can see where you are" sightline from each hidden space.
3. **Sapienza → "Swiss-cheese sandbox with authored threads."** One memorable landmark-and-target core. A spiral (snail) wrap of streets, roofs and interiors around it with no dead ends and many entries. Two to three hand-authored opportunity stories layered on top as optional guidance. Keep the targets' routines tight.
   *Agent application:* produce a connectivity graph and check that every node has at least two ways in and that there are no dead ends. Then write opportunity threads as chains of (discovery → disguise/item → staged moment) and confirm each one reaches the target.
4. **Ravenholm → "Change the genre to showcase the new tool."** Right after the player gets a transformative tool, put them in a space where that tool is the best answer: horror pacing, scarce ammo, ammo-in-the-world.
   *Agent application:* when a level follows a new ability, list which environmental props become weapons or tools under that ability. Seed the level with them and cut supply of the alternatives.
5. **Silent Cartographer → "Bounded open objective."** A clear goal (find X on this island) in a space whose edges are natural (sea, cliffs), with several landings and approaches. Underneath, a beat order that still ramps.
   *Agent application:* give the player one sentence of goal and two or three viable approach routes. Keep a hidden beat chart underneath so the intensity still escalates whatever the route.
6. **Dust2 → "Simple figure-eight with role-split lanes."** Two objectives, three routes, chokepoints at arches, one long sightline lane and one close-quarters lane, readable landmarks. Paper first. Add character only after the flow works.
   *Agent application:* for competitive maps, start from a figure-eight graph. Check spawn-to-objective timings for symmetry of *opportunity*, not of geometry, and give each lane a distinct weapon or role identity.
7. **Celeste Farewell → "Mechanic as metaphor, ending in a crescendo."** New mechanics chosen to fit the theme. The easy early stages teach them, a gate splits off the hard half, and it ends on the longest no-checkpoint gauntlet combining everything.
   *Agent application:* pick the mechanic that expresses the level's emotional theme. Build a teach → combine → climax sequence and place a checkpoint or gate where the difficulty spikes.
8. **Mario → "One gimmick, four acts."** Introduce the gimmick safely, develop it, twist it, conclude, then throw it away.
   *Agent application:* for any new element, write the four beats explicitly before blocking out, and refuse to reuse the gimmick as filler later.
9. **Doom → "Geometry that enforces the core loop."** If the combat wants aggression, build arenas that punish staying still (no safe cover, health and ammo in the middle of the fight, loops around the arena).
   *Agent application:* state the desired player behaviour in one line, then audit every cover piece and pickup placement against it.
10. **Dark Souls → "The loop that reveals itself."** Long outward journey, then a one-way shortcut (a door or lift that opens only from the far side) drops the player back at the hub they thought was far away.
   *Agent application:* in a lock-and-key graph, add one-way edges that open from the far side and connect deep nodes back to the hub. Check that each shortcut cuts the return path by a large share.

- Unsourced in this session, so treat as my own design knowledge, not evidence: Portal 2 (rule-breaking, Wheatley's chambers), RE2 Remake RPD (a hub re-traversed under a stalker threat), Outer Wilds (knowledge as the only key), Inside (rule broken once at the climax), It Takes Two (one mechanic per section, then discard), Uncharted 2 train (a moving set piece). They fit the same recipes, but the report must not present them as sourced.

### Gaps
- Primary-source quotes for Ravenholm (Valve commentary, *Raising the Bar*), Silent Cartographer (Griesemer/Lehto long-form), Doom's GDC talk content (members-only), Dark Souls (*Design Works* full text) and Sapienza (PC Gamer article body failed to load) were not read.
- Dana Nightingale's prototype thread about Clockwork Mansion (blog.hyperx.com) is blocked by the sandbox network allowlist.
- Not researched for lack of tool budget: Dishonored 2 "A Crack in the Slab", Portal 2, RE2 RPD, Mario Odyssey/Wonder, TotK/BotW, Celeste Ch. 7, Uncharted 2, It Takes Two, Outer Wilds, Inside, Prey, Elden Ring, Astro Bot, Hollow Knight, THPS.

## Q2. What is the common recipe? The quality multipliers

### Takeaway
Across the sourced cases, the multipliers are: (1) one bold idea that changes the player's *relationship to space*; (2) proof in a cheap prototype by one person before commitment; (3) a willingness to spend disproportionate time on a single-use level; (4) trusting the player to learn without hand-holding; (5) solving the idea's built-in failure mode, usually disorientation or staleness, with deliberate countermeasures; and (6) simplicity of structure under the spectacle.

### Cited Findings
- *Spatial-relationship idea:* two overlaid timelines ([VICE](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)), a transforming house with a backstage ([Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)), a snail-shell town with no dead ends ([Wikipedia/RPS](https://en.wikipedia.org/wiki/Sapienza_(Hitman))).
- *Cheap proof first:* Keating's puzzle-and-combat prototype "to show it had some design legs" ([VICE](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)); action blocks by one person over a few days to a week, culled from 100-200 ([Game Developer](https://www.gamedeveloper.com/design/understanding-i-titanfall-2-i-s-action-block-level-prototyping-process)); Clockwork prototypes on the old engine ([Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)); Dust2 on paper first ([johnsto.co.uk](https://www.johnsto.co.uk/design/making-dust2)).
- *Disproportionate investment in a single-use level:* Effect and Cause took the most time of any level ([Game Developer](https://www.gamedeveloper.com/design/the-idea-for-i-titanfall-2-i-s-most-iconic-level-predates-the-series-itself)); Clockwork Mansion is used once, "against AAA norms" ([Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)); Farewell "went way over-schedule" ([EXOK](https://exok.com/posts/2019-11-25-chapter-9-design/)).
- *Trust the player:* "We end up not giving players enough credit" ([VICE](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)).
- *Counter the idea's failure mode:* Clockwork's orientation safeguards ([Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)); Effect and Cause's short length prevents staleness ([VICE](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)); Sapienza's no-dead-ends rule prevents getting lost ([Wikipedia/RPS](https://en.wikipedia.org/wiki/Sapienza_(Hitman))).
- *Simplicity under spectacle:* Dust is "little more than a figure-of-eight"; simplicity and concise connectivity are the key ingredients ([johnsto.co.uk](https://www.johnsto.co.uk/design/making-dust2)).
- *Character comes after flow:* the Dust2 alpha "lacked any character" until specific spaces were reworked ([johnsto.co.uk](https://www.johnsto.co.uk/design/making-dust2)).
- *Contrast with neighbours:* Sapienza's daytime calm vs Paris's night gala ([Wikipedia](https://en.wikipedia.org/wiki/Sapienza_(Hitman))); Ravenholm as "a totally different environment" ([Wikipedia [snippet]](https://en.wikipedia.org/wiki/Ravenholm)).
- *Escalation to a crescendo:* Farewell ends on the longest no-checkpoint sequence ([EXOK](https://exok.com/posts/2019-11-25-chapter-9-design/)); Celeste chapters end on a combination of everything learned ([Medium [secondary]](https://medium.com/swlh/how-to-design-breathtaking-2d-platformer-levels-e8a261cdac93)); Mario's four-act structure ([Kotaku [secondary]](https://kotaku.com/1691977047)).
- *Spin-off value as justification:* the Clockwork tech touched nearly every map ([Game Developer](https://www.gamedeveloper.com/design/level-design-deep-dive-i-dishonored-2-s-i-clockwork-mansion)).

### Inferences
- **Quality-multiplier checklist** (my synthesis). A level moves from competent to acclaimed when it:
  1. States its core idea in one sentence that names a change in the player's relationship to space or a rule.
  2. Proves that idea fun in an ugly prototype within days.
  3. Uses the idea densely, then *stops* before it goes stale. Short beats long.
  4. Teaches by doing, not by text.
  5. Names the idea's built-in failure mode (disorientation, staleness, getting lost, unfair difficulty) and designs a specific countermeasure.
  6. Keeps a simple, legible skeleton (a figure-eight, a hub-loop, a spiral) under the spectacle.
  7. Contrasts sharply with the levels around it, in tone, time of day or genre.
  8. Ends on a crescendo that combines everything.
  9. Lets the player author their own route (sandbox opportunities, approach choice).
- Competent levels tend to do 4, 6 and 8. The acclaimed ones add 1, 3, 5 and 7, and their teams paid for it in schedule.
- *Agent application:* before blocking out, an agent should write a one-line "core idea" and a one-line "failure mode + countermeasure". It should refuse to call a level "great" if the core idea could be swapped for any other level's idea without changing the layout.
- *Anti-copying rule:* ask "which verb of *this* game does the idea grow from?" If the answer is a verb the target game lacks, the idea is being copied, not adapted.

### Gaps
- No primary source tested whether "rule broken once" or "power given then taken away" are recurring developer intentions. These are commonly cited by critics (e.g. GMTK), but none were verified this session.
- No quantitative data links these multipliers to review scores or awards.

## Q3. Concrete numbers

### Takeaway
Hard numbers are rare in developer accounts. The usable ones are: action blocks took "a few days to a week" each, by one person, and Respawn made 100-200 per project; Effect and Cause had at least two major revisions and the longest dev time in the game; Farewell was scoped at 30-50 screens before it grew; Dust2 took "a couple of days" from paper to build and has two bomb sites on a figure-eight.

### Cited Findings
- Action blocks: one person, "a few days to a week", "somewhere between 100 and 200" on the previous project. — [Game Developer [fetched]](https://www.gamedeveloper.com/design/understanding-i-titanfall-2-i-s-action-block-level-prototyping-process)
- Effect and Cause: two stacked copies of the map (past above present); "at least two major revisions" (author's wording). — [VICE [fetched]](https://www.vice.com/en/article/a-behind-the-scenes-look-at-the-best-mission-in-titanfall-2)
- Farewell: planned at 30-50 screens; the final screen is the game's longest no-checkpoint sequence. — [EXOK [fetched]](https://exok.com/posts/2019-11-25-chapter-9-design/)
- Dust2: paper-to-build in "a couple of days"; released March 2001, nearly two years after Dust; layout unchanged after release. — [johnsto.co.uk [fetched]](https://www.johnsto.co.uk/design/making-dust2)
- Mario courses: four acts per gimmick (kishōtenketsu). — [Kotaku [snippet, secondary]](https://kotaku.com/1691977047)
- Sapienza: Metacritic 84 (PC/PS4), 79 (Xbox One). — [Wikipedia [fetched]](https://en.wikipedia.org/wiki/Sapienza_(Hitman))

### Inferences
- *Agent application:* budget prototypes like action blocks, in days per idea, and generate many, expecting most to be culled. Reserve the extra schedule for the one or two levels whose idea survives the cull.

### Gaps
- No sourced figures for Clockwork Mansion (rooms, configurations, dev time), Sapienza's size or NPC count, Ravenholm's length, or Silent Cartographer's playtime. Published playtimes on fan wikis were not checked.
