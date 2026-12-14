# v1.2.0 work in progress: handoff for the next session

Goal (from the user): use skill-creator + deep-research to make the next version of the level-design skill
better than 1.1.0 in every way, especially at producing **original, surprising, fun** levels on par with top
professional designers. Branch: `claude/exciting-newton-tdnbdl`. Run `dev/v1.2.0/sync.sh "message"` to save
and push progress (copies research notes, report and eval workspace into this folder).

`dev/` is development material only; delete it (or leave it out of the merge) before release. It is outside
`skills/`, so it is never packaged.

## Where things live
- Research notes (5 topics): `dev/v1.2.0/research_notes/Original fun level design methods/`
- Research report: `dev/v1.2.0/reports/Original fun level design methods.md` (written last)
- Eval workspace (skill-creator layout): `dev/v1.2.0/workspace/` (live copy in `level-design-workspace/`, git-ignored)
  - `skill-snapshot/` = the 1.1.0 skill, used as the baseline (`old_skill`)
  - `iteration-1/<case>/old_skill/outputs/response.md` = baseline answers; `with_skill/` = new version's answers
- Test cases: `skills/level-design/evals/` (3 new in this version: `original-puzzle-mechanic-set`,
  `fps-memorable-campaign-level`, `boring-level-make-it-fun`)

## Status checklist (update as you go)
- [x] Deep research: 5 note files done
- [x] Research report written
- [x] Baseline (1.1.0) runs: 11/11 done
- [x] Skill edits for 1.2.0: ideation.md, playthrough-sim.md, rule_solve.py (+template, tests), grid_paths.py (+tests), graph_check :::class fix, beat_lint --preset, rubric criterion 13, brief idea card, SKILL.md workflow/task modes, cross-links, SOURCES §28, README, version 1.2.0 in all manifests. Snapshot for test runs: workspace/skill-new/
- [ ] New-version runs (`with_skill`) for all 11 cases
- [ ] Grade (grading.json per run), blind A/B comparison on the creative cases, aggregate benchmark, static eval viewer
- [ ] Version bump in all 5 manifests, unit tests, README update, commit, push

## Findings so far that drive the plan
1. Baseline outputs are correct and well verified (solver/checker use is strong). The weak spot is ideation:
   the "3 concepts" stage is one-liners and there is no method for finding the one great idea,
   the signature moment, the aha, or for judging fun by simulated play-through.
2. **Example fixation**: the lift-detour baseline copied the skill's own worked example structure
   (Jansson & Smith 1991: designers copy features of examples they've seen). Worked examples must be
   framed as "the format, not the idea", and ideation should happen before reading examples.
3. Research: LLM outputs are homogeneous (Wenger & Kenett 2025); "be creative" prompts barely help;
   chain-of-thought brainstorming / verbalised sampling with many candidates + cull does. Solver-gated repair loops
   with bounded rounds; difficulty measured by solver, not size. Studios: Mario Wonder 2,000+ sticky-note ideas,
   "no different from previous games" veto, "take everything to the extreme"; Respawn action blocks (100-200 tiny
   prototypes, keep standouts); Traynor "find an interaction and force it", "things almost happen";
   Teikari/Hazelden reverse-engineer from a single interaction, whack-a-mole bypasses; Knoblich/Ohlsson insight =
   constraint relaxation / chunk decomposition. Judging fun: persona walkthroughs, HEP heuristics, Roohi 2021 /
   Xiao & Yang 2024 agent playtesting predicts difficulty rank (human-like > optimal agents).

## Planned 1.2.0 changes
- New `references/ideation.md`: idea quota from many lenses → cull with explicit veto tests → push to extreme →
  find the signature moment → develop with kishōtenketsu; anti-fixation rules (ideate before examples; examples
  show format only); originality check against known levels.
- New `references/playthrough-sim.md` (or section in fun-checks): moment-by-moment simulated play-through with
  personas (first-timer, explorer, speedrunner, struggling player), "nobody saw the ladder" visibility audit,
  interesting-decision count, memorability test ("what will players tell friends?").
- New "quality multipliers" / set-piece and aha guidance (from case studies) in principles or ideation.
- SKILL.md: stage 0 rewritten (divergent ideation with quota + veto + signature moment), new stage for
  simulated play-through before self-review; "make it fun" task mode; guard against copying worked examples.
- Possibly: a generic puzzle-solver harness for custom mechanics (baseline for original-puzzle case will show
  whether agents had to write their own solver each time — if so, bundle one).

## Extra findings from baselines (to act on)
- Original-puzzle baseline wrote its own solver (recoil.py/search.py) -> bundle `scripts/rule_solve.py` (done, needs tests).
- Tactics baseline wrote its own route-length and line-of-sight scripts -> consider a `grid_paths.py` (terrain-cost distances, LOS between marked points).
- graph_check.py bug: Mermaid nodes with `:::class` suffix (e.g. `A[Bonfire]:::cp --> B`) are left unparsed -> fix + test.
- beat_lint.py: soulslike levels fail the default 10 s retry budget; tactics (permadeath) has no deaths column -> add `--preset` (soulslike, tactics/permadeath) and document.
- Walljump baseline: every climb used the same shape; "develop" = bigger numbers. Ideation ledger rule "each use adds a variable" addresses it.
- Lift-detour baseline copied the skill's worked example -> anti-fixation rule + label examples as format only.

## Iteration-2 candidates (seen in 1.2.0 runs)
- Both critique runs (old and new) hand-wrote searches for wall edits that fix an unsolvable puzzle or close a shortcut -> consider `grid_puzzle_solve.py --repair` (try single/double wall add/remove, report minimal edits that make it solvable / remove the shortcut / keep the intended solution optimal).
- New critique run ranked the 6 Hz flashing (seizure risk) 3rd, baseline ranked it 1st. Consider a rule: safety (photosensitivity) problems lead the critique regardless of design severity.

## Evaluation status (live)
- Grading: one grader agent per case grades old_skill and with_skill -> `<run>/grading.json` (prompt template: dev/v1.2.0/blind/grader_prompt.txt).
- Blind A/B: dev/v1.2.0/blind/blind.py <cases> builds /tmp/.../blind/<case>/{A,B} and a prompt; mapping saved in workspace/iteration-1/<case>/blind_mapping.json; result in <case>/comparison.json.
- Then: aggregate (skill-creator scripts.aggregate_benchmark), analyst notes, static viewer (eval-viewer/generate_review.py --static).

## Job table (rebuild it with the status command below; a fresh session re-runs anything missing)
Status command: `cd level-design-workspace/iteration-1 && for c in */; do c=${c%/}; echo $c $(ls $c/*/outputs/response.md $c/*/grading.json $c/comparison.json 2>/dev/null | wc -l); done` (11 = run old+new, graded both, compared... count: 2 responses + 2 gradings + 1 comparison = 5 per case)
Grading prompt: dev/v1.2.0/blind/grader_prompt.txt (fill CASE / ASSERTIONS from eval_metadata.json). Blind A/B: `python3 dev/v1.2.0/blind/blind.py <case>`, then a fresh agent with the generated prompt file.

Blind A/B results so far (winner): boring=NEW, sokoban=NEW, lift=NEW, tactics=NEW, KZ=NEW; critique=OLD (safety-first order, go/no-go; fixed in skill since), facts=OLD (near tie), walljump=OLD (new run hand-claimed an alternative wall-jump model that fails; rule added since). castle=NEW, FPS=NEW, original-puzzle=OLD (new aha level solvable by exploring; long walks with few decisions). FINAL: NEW 7 - OLD 4.
After that: rule_solve.py got explorer_solve_rate + costly_choices + warnings; ideation §9 'prove the impasse' rule. Eval note: original-puzzle grader #5 should require solver evidence that the wrong idea is playable and fails (suggested by grader; not changed, to keep 1.2.0 grades comparable).

Fixes made after the runs (not in the tested snapshot, need a re-run to measure): critique verdict + safety-first order; ambiguous rules -> script every reading; jump_links skip-scan distance fix; puzzle_repair.py.

## Iteration 2 (verify post-test fixes on the 4 lost cases)
- Snapshot of current skill: workspace/skill-new2/. Runs: workspace/iteration-2/<case>/with_skill/ (old_skill copied from iteration-1).
- Cases: critique-seeded-defects, level-design-facts-check, platformer-walljump-world2, original-puzzle-mechanic-set.
- Then blind A/B vs old_skill (blind.py with W pointed at iteration-2), grade, regenerate viewer with --previous-workspace iteration-1.
- Iteration-2 results (current skill vs 1.1.0, blind): walljump=NEW (fix worked: both wall-jump models scripted), critique=OLD (narrow: repair lost the designer's 'which box first' intent; since fixed by depth-ranked puzzle_repair + intent rule, deadline grouping), facts=OLD (narrow: flash rules wording; since fixed in accessibility.md). Pending: original-puzzle.
- Iteration-2 original-puzzle=OLD (narrow, 9.7 vs 9.0: new "build your own idol" twist praised, but level 5 was 29 moves of mostly walking; run disclosed the solver's long-walk warning instead of fixing it). Fix after: "warnings are fixes, not caveats" + compactness rule (ideation §9, puzzle-verification).

## Final status (1.2.0)
- Blind A/B over 11 cases vs 1.1.0: iteration 1 = NEW 7 / OLD 4; after iteration-2 fixes the wall-jump case flipped to NEW (=> 8 / 3). The 3 remaining losses are narrow (scores within 0.7) and each has a further fix in the skill that has not been re-measured.
- Remaining ideas for 1.3.0: re-run critique, facts and original-puzzle with the final skill; strengthen assertions (graders flagged most as presence checks); description-trigger optimisation (skill-creator run_loop) once the user agrees.
