# Simulated Play-through: Playing the Level in Your Head

## Contents
1. What a simulated play-through can and can't tell you
2. When to run it
3. The personas
4. The per-beat walk
5. Visibility audit: "nobody saw the ladder"
6. Quality pass: decisions, first 30 seconds, memorability
7. Fixing what the walk found
8. Ranking, not scoring; handing off to real playtests
9. Output format
10. Review checklist

> Confidence tags: untagged claims come from developer statements, primary sources or well-documented analyses (see `SOURCES.md`). **[convention]** = practitioner practice or a tunable default with no source behind the number. **[contested]** = sources disagree. **[unverified]** = could not be checked; don't quote it as fact. **[synthesis]** = an inference drawn across several sources.

---

## 1. What a simulated play-through can and can't tell you

Scripts prove a level is valid; they can't tell you whether a first-time player sees the ladder, understands the twist, or is bored by minute six. Before showing a design, walk it as players would. Know the evidence before trusting the result:
- **Expert review finds many problems, but not all of them.** In the HEP study an expert heuristic review of a mock-up found more issues than user testing, but fatigue, pacing variety and replay problems "would only be found from observing the actual players playing" (Desurvire et al., CHI 2004; one evaluator, 4 users, one game: weak evidence).
- **Simulated players rank difficulty fairly well.** LLM players' failure rates correlated with human difficulty at r = .624 (Wordle, 529 puzzles) and r = .871 / .710 (Slay the Spire Act 1 / Act 2 bosses), while a near-optimal solver did not (r = .075); the authors recommend comparing "relative difficulty … among a series of challenges", not judging one in isolation (Xiao & Yang 2024). AI-agent play predicted human pass rate across 168 levels and 95,266 players, and the agent's *best-case* runs predicted humans better than its average runs (Roohi et al., CHI PLAY 2021).
- **Agent judgement disagrees with humans on fun.** In a 2026 benchmark, agent playtesting ranked two systems in the opposite order from human players, and two builds with near-identical functional scores got human-preference scores of 69 and 26 (3D GameDev Arena, preprint).

So the walk is good at **structure** (can the player find, read and attempt everything), **difficulty order** and **pacing shape**, and poor at **feel and fun**. Use it to fix the first three and to turn the last into specific playtest questions (§8). Valve's lesson applies: designers go from "We got idiots for playtesters" to "It's not their fault, it's our fault", because "Nobody saw the ladder. The entire playtest broke." (Faliszek, 2008).

## 2. When to run it

**If the level runs, play it instead** (`build-look-play.md`, `iterate.md` §3). This walk is for paper designs, engines you can't run here, and personas you can't play.

- **Design (stage 6 of the workflow):** after the layout or spec exists and the scripts pass, before self-review. Fix what it finds, then score with `review-rubric.md`.
- **Critique:** step 3 of the critique workflow (`playtesting-and-critique.md` §1) is this walk applied to someone else's level.
- **"Make it fun / it's boring" requests:** walk the current level first, then the redesign; the difference is the argument for the change.
- **Level sets:** walk each level quickly and rank them (§8).

Scale [convention]: a single puzzle needs the first-timer walk and the visibility audit; a full level needs all personas.

## 3. The personas

Each persona is a different weighting of what the player wants (procedural personas in MiniDungeons differ only in utility weights for treasure, monsters, speed and survival; Holmgård et al.). Play each one honestly: it knows only what the game has taught so far, looks where the camera points, and takes the most obvious action first.

| Persona | Wants | Knows | Typical finding |
|---|---|---|---|
| **First-timer** | Progress; follows the strongest cue | Only what earlier beats taught | Missed cue, unclear goal, untaught test, wrong first try that isn't readable |
| **Explorer** | Every corner, secrets, lore | Same as first-timer, plus curiosity | Empty dead ends, unpaid vistas, rewards that can't be seen before the risk |
| **Expert / speedrunner** | Fastest route, skips | Everything, including movement tech | Unintended skips and sequence breaks, padding, forced slowdowns, choke points that waste time |
| **Struggler** | To survive | Basic controls; slow reactions; misreads | Where deaths cluster, replay cost per death, unrecoverable states, punishment while teaching |
| **Lost player** | Wanders after missing one cue | Same as first-timer | Where they end up, how long until the critical path is visible again, softlocks |
| **Game-specific** | Add one if the genre needs it: the fighter who rushes every enemy, the stealth ghost, the co-op pair who split, the player who refuses the main tool | — | Encounters with one viable strategy; spaces broken by an alternate playstyle |

## 4. The per-beat walk

Walk the critical path beat by beat (use the beat chart's rows), then the optional branches. For each beat, write one line per persona that finds something, answering these questions (adapted from the cognitive walkthrough and HEP heuristics):
1. **Goal:** what does the player think they are trying to do right now? Is that what the designer wants?
2. **Sight:** standing at the entrance, what do they see first? Is the goal, exit or next landmark visible or implied?
3. **First try:** what is the most obvious action? What happens when they do it? If it's wrong, does the space say *why* (readable failure) and point toward the right idea?
4. **Link:** will the player connect the action to the goal? (A lever 4 m from a door it opens: yes. A switch two rooms away with no sound or camera cue: no.)
5. **Feedback:** after success, is the state change loud enough to notice? Valve found that "even after solving the puzzle, some players didn't realize that the gates were now open" (HL2 commentary).
6. **Decision:** what real choice is posed here (§6)?
7. **Cost:** if they fail, what do they lose (seconds of replay, items, progress)? Is it attributable?
8. **Feeling:** what does this beat feel like for this persona, and does it match the beat chart's Emotion column?

Write the walk concretely: positions, sightlines, timings and numbers from the spec ("enters at the south door, faces north; the lift is behind the left pillar, outside the 70° view cone; nearest cue is sound only"), not generalities ("the player explores the room"). A walk that never surprises you was probably not done from the player's position.

## 5. Visibility audit: "nobody saw the ladder"

List every **critical affordance**: everything the player must notice to progress (exits, ladders, levers, climbable ledges, the first hook point, the weak wall, the key). For each one, from the position where the player first needs it:

| Affordance | Seen from | In normal view? (camera pitch, FOV, not behind the player) | Cue channels (≥ 2) | Competing attractors | Verdict |
|---|---|---|---|---|---|

- **≥ 2 independent cues** for every critical-path decision (`principles.md` §2).
- **Within normal camera pitch**: gamepad players rarely adjust pitch, so critical information above or below eye level needs a leading cue (`principles.md` §2).
- **Competing attractors**: a brighter, louder or moving thing nearby that pulls the eye away from the real route. Either make it the route or quiet it.
- **Affordance language**: the ladder looks like every other usable ladder; a lookalike that doesn't work breaks trust (`principles.md` §4).

Any "no" on a critical-path affordance is a blocker: fix it before presenting the design.

## 6. Quality pass: decisions, first 30 seconds, memorability

**Decision census.** Per beat, count *interesting* decisions: Sid Meier's sense, where the choice involves a trade-off and the right answer depends on the player's situation (Meier, GDC 2012). "Left door or right door, both identical" doesn't count; "the short route past the sniper or the long route with cover, and you're low on health" does. Flag 3 or more consecutive beats with none [convention], and any stretch over 120 s without a choice (`beat_lint.py` checks the chart's Choice column; this checks that the choices are real).

**First 30 seconds.** HEP's heuristic: "The first player action is painfully obvious and should result in immediate positive feedback." Walk the opening as the first-timer: what do they do in the first few seconds, and what does the level give back?

**Other HEP checks worth running at level scale** (Desurvire et al. 2004): no repeated penalty for the same failure; "apply pressure but not frustrate"; teach skills right before they're needed.

**Memorability test.** Answer in one sentence each [synthesis; `ideation.md` §7, §11]:
- What will a player tell a friend about this level? If the answer is generic ("it had some fights"), the level lacks a signature moment: go back to `ideation.md`.
- Where is the idea first promised, and where is it paid off?
- Which quality multipliers (`ideation.md` §11) does it have, and which is the cheapest missing one to add?
- How does this level contrast with the one before it?

**Fun checks.** Run the evidence-labelled table in `fun-checks.md` §3 on the beat chart; the walk supplies the per-beat evidence it needs.

## 7. Fixing what the walk found

Rank the findings by player impact (blocks progress > causes confusion > causes boredom > polish). For each: the beat, the persona, the evidence from the walk, the fix, and its cost (cheap / medium / expensive). Prefer the cheapest fix that removes the cause: add a second cue before moving geometry; move geometry before adding a mechanic. After fixing, re-run the scripts that cover the changed parts and re-walk the affected beats. Show the user the fixes as a short "what changed after the play-through" list, not the raw walk.

## 8. Ranking, not scoring; handing off to real playtests

- **Rank levels in a set** by simulated difficulty and compare with the intended order; solver metrics (`rule_solve.py`, `grid_puzzle_solve.py --metrics`) give the numbers, the walk gives the human-like read. Flag inversions. Don't present a single level's simulated difficulty as an absolute ("this is a 6/10").
- **Report spread, not just the typical run**: the first-timer's worst beat and the expert's best skip both matter (Roohi et al.: best-case agent runs predicted humans better than averages).
- **Hand off fun as hypotheses.** Everything the walk can't settle (feel, pacing, whether the twist delights) becomes a playtest question with what to watch and a pass condition: "H2: ≥ 6 of 8 first-time players use the water-whip on an enemy in the reservoir fight without prompting; watch for players who only melee." (`assets/hypothesis-card.md`). Put the beats you are most attached to first: those are where designer blindness is most likely.
- In an engine with build access, run the real build: live checks found problems that type checks and unit tests missed (3D GameDev Arena, 2026, preprint).

## 9. Output format

Keep the walk itself out of the answer unless the user asks for the process. Show:
- **Findings fixed** (one line each: beat, persona, problem, fix), and
- **Open questions for playtest** (the hypotheses), and
- one line of verification: "Walked as first-timer, explorer, expert, struggler and lost player; 5 issues fixed, 3 open questions for playtest."

## 10. Review checklist

- [ ] Every critical-path beat walked as first-timer, explorer, expert, struggler and lost player (single puzzle: first-timer)
- [ ] Walk written from concrete positions, sightlines and numbers
- [ ] Visibility audit table: every critical affordance in normal view with ≥ 2 cues; no unresolved competing attractor
- [ ] Decision census: no 3+ beats without an interesting decision; first action obvious with immediate feedback
- [ ] Memorability: the tell-a-friend sentence is specific; promise and payoff placed
- [ ] Findings ranked by impact, fixed cheapest-first, scripts and walk re-run on the changed parts
- [ ] Difficulty reported as a ranking across the set; fun left as specific playtest hypotheses
