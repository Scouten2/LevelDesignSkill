# Ideation: Finding the Idea a Level Is About

**Making one level? Read §3, §5, §7 and §8 and skim the lens names in §4.** About a third of the file; the rest is background for flagship levels, puzzles (§9) and reviews. SKILL.md step 2 is the same method in short, so don't run both.

## Contents
1. Why this file exists
2. The idea pipeline at a glance
3. Seed quota: generate wide before you look at anything
4. Lenses that produce seeds
5. Cull: the veto tests
6. Push to the extreme, then scale back
7. The idea card
8. Spend the idea: development ledger
9. Convergent or divergent: tag every challenge
10. Signature-moment patterns
11. Quality multipliers: what separates acclaimed levels from competent ones
12. Anti-fixation and anti-copying rules
13. Worked example (a short pass, for format only)
14. Review checklist

> Confidence tags: untagged claims come from developer statements, primary sources or well-documented analyses (see `SOURCES.md`). **[convention]** = practitioner practice or a tunable default with no source behind the number. **[contested]** = sources disagree. **[unverified]** = could not be checked; don't quote it as fact. **[synthesis]** = an inference drawn across several sources, not tested as a whole.

---

## 1. Why this file exists

A level can be valid, well paced and well signposted and still be forgettable. What players remember is usually one idea that changed how they related to the space: two copies of one facility you flip between (*Titanfall 2*, "Effect and Cause"), a house that rebuilds itself when you pull a lever (*Dishonored 2*, "Clockwork Mansion"), a town you can enter from anywhere (*Hitman*, Sapienza). Those ideas were not waited for; they were found by volume and selection:
- Nintendo's *Super Mario Bros. Wonder* team wrote "over 2,000!" idea notes, prototyped on the spot, and shipped badges that were "the top picks from more than 50 prototypes" (Nintendo, Ask the Developer Vol. 11, 2023).
- Respawn built "somewhere between 100 and 200" one-person "action blocks" for *Titanfall 2*, each made in "a few days to a week" with "no constraints", and kept the standouts (Game Developer, 2017).
- *Patrick's Parabox* shipped 364 puzzles and left over 600 drafts unused (Traynor, GDC 2024).

Language models need this discipline more than people do. Measured weaknesses: model outputs are far more alike than human ones, and a "be very creative" prompt barely helps (Wenger & Kenett 2025: population variability 0.459 vs 0.738 for humans; 0.576 with the prompt); prompts in level-generation contests converged on one structure until diversity was scored (ChatGPT4PCG 2, 2024); models trained on a few famous levels mostly reproduced them (Todd et al. 2023: novelty 0.09); designers of every kind copy features of examples they have just seen, flaws included (Jansson & Smith 1991). What helped was structural: many candidates then selection, reasoning through a brainstorm, explicit diversity axes (Meincke et al. 2024; verbalised sampling, 2025), and parallel rather than serial development (Dow et al. 2010, n = 33).

So treat originality as a procedure you run, not a mood you ask for. Run it at stage 0 of every level that is meant to be new, and whenever a user asks for something "memorable", "fresh", "fun", "not a clone" or "like the best levels in the genre".

## 2. The idea pipeline at a glance

```
seed quota (§3–4) → cull with vetoes (§5) → extreme, then scale back (§6) → idea card (§7)
  → development ledger (§8) → tag challenges (§9) → brief and structure (process.md)
```

Scale it to the request [convention]: a puzzle room or one-shot level needs 6–8 distinct directions and two finalists; go to 12–20 seeds and three developed concepts only for a flagship level with time to spare; a world needs a pool per region. Spread matters more than count. A quick question gets none of this.

Show the user the result, not the machinery: the chosen idea, its signature moment, one line on the runners-up, and how the idea is developed. Put the full seed list in an appendix only if they want the process.

## 3. Seed quota: generate wide before you look at anything

0. **Rule out the predictable.** Write the two or three versions most designers (and you, by default) would hand in for this brief. They are off the table unless one is chosen on purpose. Then plan 6–8 directions that differ in the player's *role*, the *rule of the space* and the *feeling*, and seed from each. Rerunning one prompt gives near-copies (separate sessions of one 2024 model scored 0.452 on idea diversity against 0.773 for people; newer models vary; Terwiesch et al. 2026). In that study random personas (0.757) and random constraints (0.735) spread ideas furthest. If you have subagents, give each a different direction.
1. **Before reading any example level, reference file example, or recalling famous levels**, write the seeds. Examples anchor ideas (Jansson & Smith 1991); this skill's own worked examples are formats, not ideas (§12).
2. Write **one-line seeds** (6–8 normally, 12–20 for a flagship level), each from a different named lens (§4). A seed is a sentence about what the player *does* or how the space *behaves*, not a theme: "the floor tilts toward whoever is heaviest" is a seed; "a pirate ship" is not.
3. Tag each seed with a **typicality guess**: how likely is it that another competent designer, given this brief, proposes it? (high / medium / low). This is the verbalised-sampling move: asking for answers *with* estimated probabilities surfaces the tail instead of the mode (arXiv 2510.01171, 2025). Keep at least two low-typicality seeds alive into the cull.
4. Reason the brainstorm out rather than listing instantly: for each lens, first write what the game's verbs and setting make possible, then the seed (chain-of-thought brainstorming produced the most diverse ideas in Meincke et al. 2024).
5. No judging while generating. Cutting happens in §5, all at once.

## 4. Lenses that produce seeds

Every lens starts from what *this* game has: its verbs, systems, enemies, setting and camera. An idea that grows from a verb the game lacks is pastiche [synthesis from case studies].

| Lens | Prompt to yourself | Source of the lens |
|---|---|---|
| Verb mutation | Take one verb and change its context, target, direction or cost: the grapple pulls the *level* instead of you; the jump works only on the beat | Hayashida's develop/twist; Traynor "find an interaction and force it" |
| Mechanic pair | Write the matrix of verb × verb, verb × enemy, verb × hazard; keep cells that are surprising but lawful | Traynor GDC 2024 ("Enumerate mechanic pairs"); Blow ("test it with everything in your world") |
| The space does the action | Instead of the player warping, moving or transforming, the *level* does | Tezuka's veto that produced the Wonder pipes (Nintendo, 2023) |
| Setting-native system | What system does this place *really* have (tides, shift changes, assembly line, rail schedule, water level, gravity, power grid)? Make it a level mechanic the player can read and use | Carrier: rooms keep "specific functions that the player could relate to" (Clockwork Mansion, 2017) [synthesis] |
| Outside-domain mechanism | Borrow a working mechanism from outside games: a kinetic sculpture, a lock, an orrery, a sluice, a theatre fly system | Clockwork Mansion was inspired by Bob Potts' kinetic sculptures (Game Developer, 2017) |
| State / time | Two states of one space (past/present, flooded/drained, lit/dark, before/after) the player switches or causes | Effect and Cause (Keating, VICE 2016) |
| Role or power reversal | Hunter becomes hunted; the strongest tool is taken away; the player defends instead of attacks | [convention] widely used; Ravenholm as a tone-and-tool break (HL2) |
| Scale and perspective | Shrink or grow the player relative to the space; reveal that the space is part of something much bigger | [convention] |
| Sound and rhythm | The level moves to music; enemies or platforms act on the beat | Kondo's idea that became Wonder's musical courses (Nintendo, 2023) |
| AI and enemies as tools | An enemy behaviour that the player can exploit as a route, key or weapon | Taylor #6, empowerment; immersive-sim practice |
| Information | What the player knows vs what is true: a map that lies, a sightline that reveals the solution, a rule learned by watching | Smith & Worch, environmental storytelling; Blow on surprise as information |
| Constraint | Remove something the player relies on (no jumping, one bullet, darkness, a 90-second limit) and see what the level becomes | [convention] |
| Player memory | The level remembers what the player did earlier and changes on return | Taylor #8 ("key modifier on the second pass") |
| Emotion first | Start from a target feeling (vertigo, dread, relief, smugness) and ask what space and verb produce it | Taylor #9 |
| Goal-derived | List the 2–3 goals the level must serve and ask what single idea satisfies all of them | Mouri derived Elephant Mario by asking what "checks all three of those boxes" (Nintendo, 2023) |

For puzzle games, also run the twelve generators in `puzzle-craft.md` §4; for jump puzzles, the ability-test list in `jump-puzzles.md`.

## 5. Cull: the veto tests

Score every seed against these tests at once and keep the 3 strongest survivors for parallel development (Dow et al. 2010: parallel beats serial). A seed that fails a veto is reframed once, then dropped.

| # | Veto test | Fails when | Source |
|---|---|---|---|
| V1 | **Nearest cliché.** Name the existing level, game or trope the seed most resembles | It is "no different from previous games" (Tezuka); or it is on the cliché list in `process.md` §2. Reframe (often: make the space do it), don't polish | Nintendo 2023 |
| V2 | **Grows from this game.** Which verb, system or enemy of *this* game does it exercise? | None, or it needs a verb the game doesn't have | [synthesis] case studies |
| V3 | **Changes the player's relationship to the space.** Does it change how the player moves, reads, plans or feels in the space? | It's decoration: theme, art or story only | [synthesis] Effect and Cause, Clockwork Mansion, Sapienza |
| V4 | **Not swappable.** Could it be dropped into any other layout unchanged? | Yes: the idea and the space aren't bound together | [synthesis] |
| V5 | **Has design legs.** List 4 distinct uses: introduce, develop, twist, conclude | Fewer than 4, or the uses are the same with bigger numbers | Keating's prototype "to show it had some design legs" (VICE 2016); Traynor's health metric "number of puzzles you can make in it" |
| V6 | **Readable.** What must the player keep trusting while it happens (2–3 invariants)? | The idea breaks a core rule without a setup | Sato: players must stay "confident that shells we kick will bounce back" (Nintendo 2023) |
| V7 | **Survives grey.** Is it still interesting described with no art (`process.md` §6)? | Only the art makes it interesting (unless the game's core is mood) | Gameplay first |
| V8 | **Fits scope.** Can it be blocked out in the user's time and toolset? | It needs systems the project lacks; offer a cheap variant | TLDB pre-production |

Vetoes remove the weak; they don't find the best. Compare the survivors in pairs, both ways round, on "which would a player still talk about?" (`iterate.md` §2). Creators tend to pick their safest idea, so if you hesitate between safe and strange, prototype the strange one's peak.

Report the cull in one line per finalist: "kept: X (V1 nearest = Y, reframed so the space does it; legs: a, b, c, d)".

## 6. Push to the extreme, then scale back

For the leading concept, write the "10x" version: the idea applied to the whole level, the whole screen, every enemy, the maximum number of objects. Then choose the largest scale that stays readable and fits scope. Mouri: "first, you've got to take everything to the extreme" (a little rain became a screen-filling downpour; Nintendo 2023). The extreme version usually supplies the level's crescendo even when the rest is scaled back [synthesis].

## 7. The idea card

Fill this for the chosen concept before the brief. It becomes the brief's "Concepts considered" and "Single concept" fields (`assets/level-brief-template.md`).

| Field | What to write |
|---|---|
| Core idea | One sentence: the change in the player's relationship to the space or rule |
| Grows from | The verb(s), system or enemy of this game it exercises |
| Signature moment | The one moment players will describe to a friend, written as the sentence they would say ("…and then the whole room flipped and the floor was the ceiling") |
| Promise | Where the player first glimpses the signature moment or its payoff before it happens (HL2's distant Strider "is a promise that you'll encounter this enormous thing later") |
| Invariants | 2–3 rules that never change during the level |
| Failure mode | How this idea typically goes wrong (disorientation, staleness, getting lost, unreadable state, too long) |
| Countermeasure | The specific design answer (Clockwork Mansion: "let the player be able to construct a mental picture of the house"; rooms with real functions; backstage areas "visually connected to the big areas") |
| Development ledger | The 4+ uses from V5, in order (§8) |
| Crescendo | How the end combines everything at the largest readable scale |
| Retire | Where the idea stops so it isn't reused as filler ("take it away and leave you wanting more", Keating) |
| Contrast | How the level differs in tone, pace or verb economy from its neighbours (Sapienza was a relaxed daytime town after Paris's night gala) |
| Cheapest proof | The smallest blockout or paper test that shows the idea works (one room, one person, days, not weeks: Respawn's action blocks) |

If you can't write the signature-moment sentence, you don't have an idea yet; go back to §3.

## 8. Spend the idea: development ledger

Map the idea onto teach → develop → twist → conclude (Hayashida; `principles.md` §5), then check:
- **Each use adds a variable**: a new context, a combination with another verb, a reversal, a time pressure. "The same thing but bigger" isn't development.
- **Each twist cites its setup.** Every surprise names the earlier beat whose rule makes it possible; Blow: surprise is valuable when it "still works within the game's systems". No setup → add one or cut the twist.
- **One new thought per beat.** Beside each beat write what the player has to work out there that they hadn't before. In blind comparisons, levels with a lovable premise lost their lead exactly here: throw, wait, hop three times over, or a second tunnel that repeats the first one's trick. Two thoughts a player must *discover* (tempting wrong idea first) are worth more than six smooth uses.
- **Look for the contradiction.** The strongest beats ask for two opposite states of the same tool at once: the waterfall must run while the river stays still, so where can the light go? Write down what your tool can't do both of, then build the beat where the player needs both.
- **Rides are not beats.** In a carried or flown sequence, however beautiful, hand the player a decision or a skill at least every 15 seconds or so [convention], or shorten it.
- **Dense use, then retirement.** Use the idea in most beats of the level (Hazelight: "Most of the levels in this game will have May and Cody using a new mechanic"), and end it at its peak.
- **Rest beats still belong to the idea**: a vista that previews the next use, a quiet room where the player can play with it safely.
- **Crescendo.** Celeste's Farewell ends on "the longest sequence of challenges in the game without a checkpoint" (EXOK, 2019); action levels end on the combined, largest version (§6). The crescendo is earned, so cheap retries matter more there (`fun-checks.md` #2).

Write the ledger as a column in the beat chart ("Mechanic (stage)") so `beat_lint.py` and a reader can see the progression.

## 9. Convergent or divergent: tag every challenge

Insight puzzles and systemic sandboxes need opposite discipline [synthesis from Hazelden, Teikari, BotW, Hitman, HL2 commentary]:

| Tag | Goal | Design work | Verification |
|---|---|---|---|
| **Convergent** (one forced insight) | The player has to find *the* idea | Build backward from the key move; design the wrong first model; close every bypass ("a game of whack a mole", Hazelden); recycle interesting bypasses into new puzzles | Solver: solvable, no shortcut, intended class only (`puzzle-verification.md`, `scripts/rule_solve.py` for custom rules) |
| **Divergent** (many valid approaches) | The player authors their own approach | At least 3 approaches through different systems (stealth route, vertical route, systemic trick) plus the plain one: "you can still just walk right up the front" (HL2 commentary); entrances justified by each building's function | List each approach with its route and verify each is open (graph or reach check); fun-checks #8 |

Mixing intents in one challenge confuses both designer and player: a sandbox with one secretly required trick feels broken, and an insight puzzle with an open bypass feels hollow. Tag each challenge in the beat chart or spaces table.

**The aha needs a designed impasse.** Insight comes when a plausible first model fails and the solver relaxes a self-imposed constraint or breaks a perceptual chunk apart; narrow assumptions relax more easily than broad ones (Knoblich et al. 1999; Knoblich, Ohlsson & Raney 2001). For each convergent challenge record `wrong model → constraint to relax → true insight`, make the obvious attempt visibly *almost* work (Traynor: "'Things almost happen' moments"), and make the success state loud: Valve found that "even after solving the puzzle, some players didn't realize that the gates were now open" (HL2 commentary). **Prove the impasse, not just the solution.** An aha level fails as an aha when the answer is the only thing the player *can* do (the only loop, the only push) or when an earlier level already required the same move. Check with the solver that (a) the tempting wrong idea is actually playable and fails (a dead or costly first move in `rule_solve.py`'s `first_moves`, `trap_exposure` > 0 or `costly_choices` > 0), (b) an aimless explorer rarely stumbles through (`explorer_solve_rate` well under 10%), and (c) the key move is not the key move of any earlier level in the set, and (d) the level is compact: no "long walk" warning, so nearly every move is a decision. A brilliant twist buried in 30 moves of walking loses to a plainer one that is all decision. Treat every solver warning as a fix to make before presenting, not a caveat to report. Puzzle-specific workflow: `puzzle-craft.md` §5–8.

## 10. Signature-moment patterns

Generalised from acclaimed levels. Use them as lenses for seeds, never as templates; the specific level is study material, the pattern is the tool. Each pattern still has to pass §5.

| Pattern | What it does | Studied in | Its failure mode → countermeasure |
|---|---|---|---|
| **Twin-state space** | Two aligned versions of one space; switching is the verb | Effect and Cause: "the past is on the top and the present is on the bottom… line up perfectly" | Disorientation → exact alignment; show threats in the other state |
| **The level is a machine** | The player operates (and goes backstage in) a mechanism that reshapes the space | Clockwork Mansion | Losing the mental map → rooms with real functions; backstage visually connected to rooms |
| **Swiss-cheese sandbox** | A dense space with many entrances and authored threads through it | Hitman Sapienza ("Swiss cheese design"; opportunities) | Aimlessness → authored threads/opportunities; landmarks; the front door still works |
| **Simple skeleton, strong places** | A plain loop or figure-eight under strong, named places | de_dust2 (Johnston: paper plan, "tight choke-points"; first build "lacked any character" until spaces were reworked) | Blandness → give each node a distinct job and silhouette |
| **Tone and tool break** | A level that changes the game's register and what the main tool is for | Ravenholm (gravity gun + trap town) | Whiplash → foreshadow; keep controls and rules intact |
| **Promise and payoff** | Show the big thing early, deliver it later | HL2's Strider glimpse | Forgotten promise → re-show it mid-level |
| **Space that remembers** | The return trip is transformed by what the player did or learned | Taylor #8; Dark Souls-style loops back to safety | Backtracking boredom → a new route or traversal on return |
| **Hard finale chapter** | An optional or late chapter that recombines everything at the highest difficulty, with narrative purpose | Celeste Farewell (grew because without a destination "it just wouldn't feel whole") | Wall → gate the spike; cheap retries before the finale |
| **Rule broken once** [convention] | A rule held all game is broken in one level, with a setup | widely cited; no primary source found | Feels like a bug → foreshadow, redundant cues for the changed state |

## 11. Quality multipliers: what separates acclaimed levels from competent ones

Across the documented cases [synthesis; case studies in `SOURCES.md` §28], great levels tend to have all of these; competent levels usually have the structure but not the first and last few:
1. **One bold spatial idea** in one sentence (§7).
2. **Proved cheaply** by one person in days before the team invests (action blocks; Keating's prototype).
3. **Spent densely, then retired** inside the level (§8).
4. **Trust in the player**: taught by doing; "we end up not giving players enough credit; they end up figuring it out pretty quick intuitively" (Keating) [contested: Valve's testers misread a changed state, so a *reversal* of an established rule needs redundant cues].
5. **A named countermeasure** for the idea's own failure mode (§7).
6. **A legible skeleton** under the spectacle (loop, figure-eight, spiral).
7. **Contrast** with neighbouring levels in tone, pace or verb economy.
8. **A crescendo** that combines everything (§8).
9. **Player authorship**: at least one real choice of route, approach or order (autonomy is the strongest measured predictor of enjoyment; `fun-checks.md` #7).
10. **Disproportionate polish** on the one-off level; the best ones often took the longest (Effect and Cause took more development time than any other level in the game).

Use this list in self-review (`playthrough-sim.md` §6) and in critique when a level is "fine but boring".

## 12. Anti-fixation and anti-copying rules

- **Seeds before references.** Generate §3 before opening examples, reference levels or this skill's worked examples.
- **Worked examples are formats.** `assets/example-jump-sequence.md`, the beat-chart example in `process.md` and every example in the reference files show *how to write* a spec. Don't reuse their setting, idea or geometry; if your draft resembles one, change its core idea or topology.
- **Study principles, not layouts.** When the user names a famous level ("like Effect and Cause", "like World 1-1"), extract the principle and the failure-mode countermeasure, then design a different idea that serves the user's game (`process.md` §2).
- **Self-similarity check.** For grid levels, `level_metrics.py --compare` your candidates; near-duplicates don't count as alternatives. For sets of levels or puzzles, check that no two share the same key insight unless one is a deliberate development of the other.
- **Name the resemblance.** If the chosen idea resembles a known level, say so to the user and say what is different.

## 13. Worked example (a short pass, for format only)

Brief: a 10-minute level for a third-person game whose verbs are run, climb, and a "freeze" spell that stops one object in time for 5 s. Setting: a clock-tower market. (Format only: don't reuse this idea.)

Seeds (excerpt, 14 written, 6 lenses): (a) freeze a falling crate to climb it [verb mutation, high]; (b) freeze the market's pendulum so the whole tower stops turning [space does it, medium]; (c) a merchant's cart rolls the route; freeze it to ride it [AI as tool, medium]; (d) you are *inside* the clock movement; freezing a gear reroutes the whole tower [outside-domain mechanism, low]; (e) the market only exists at noon when the gears align [state/time, low]; …

Cull: (a) V1 nearest = generic "freeze platform" puzzles, kept as a teaching use only; (b)+(d) merged: "the tower is a machine you stop from inside" (V3 changes how the player reads the space; V5 legs: freeze a gear to cross, freeze two to make a bridge, the tower freezes *you* by trapping you between gears, final: stop the great wheel to bring the market back to noon). Runners-up: (e), (c).

Idea card (excerpt): signature moment: "I froze the big gear and the whole tower stopped mid-turn, and the stairs lined up into a path to the top". Failure mode: losing the map in moving geometry → the clock face is always visible through the windows; gears move in one plane only. Crescendo: all gears frozen in sequence on a 5-second budget.

## 14. Review checklist

- [ ] 6–8 directions (12–20 seeds for a flagship level) from different lenses, written before looking at examples; ≥ 2 low-typicality seeds survived to the cull
- [ ] Every finalist passed V1–V8, or the reframe is stated; nearest cliché named
- [ ] Two finalists (three for a flagship level) developed in parallel; the choice has a reason tied to the brief
- [ ] Idea card complete; the signature-moment sentence exists and a player would plausibly say it
- [ ] Failure mode and countermeasure named; invariants listed
- [ ] Development ledger: ≥ 4 uses, each adding a variable; every twist cites its setup; crescendo and retirement placed
- [ ] Each challenge tagged convergent or divergent and verified accordingly
- [ ] Nothing copies a famous level or this skill's examples; resemblances named
