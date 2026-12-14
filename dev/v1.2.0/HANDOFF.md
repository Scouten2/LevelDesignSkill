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

## Job table (update when a job finishes; a fresh session re-runs anything not DONE)
Run prompt template: see any `Agent` prompt in this file's history, or: "Read <workspace>/skill-new/SKILL.md (or skill-snapshot/ for old_skill) and follow it; working dir <workspace>/iteration-1/<case>/<config>/outputs/; task = the prompt in <case>/eval_metadata.json; write the final reply to response.md".
Grading: prompt = dev/v1.2.0/blind/grader_prompt.txt with CASE and ASSERTIONS filled from eval_metadata.json.
Blind A/B: `python3 dev/v1.2.0/blind/blind.py <case>` then give a fresh agent the generated prompt file.

| Case | old_skill run | with_skill run | grading | blind A/B |
|---|---|---|---|---|
| level-design-facts-check | DONE | DONE | DONE (5/5 vs 5/5) | todo |
| critique-seeded-defects | DONE | DONE | todo | todo |
| boring-level-make-it-fun | DONE | DONE | todo | todo |
| platformer-walljump-world2 | DONE | DONE | todo | todo |
| soulslike-lift-jump-detour | DONE | DONE | todo | todo |
| tactics-flooded-subway-map | DONE | DONE | todo | todo |
| soulslike-vertical-castle-district | DONE | resumed (interrupted once) | todo | todo |
| fps-memorable-campaign-level | DONE | resumed (interrupted once) | todo | todo |
| sokoban-ice-teaching-levels | DONE | resumed (interrupted once) | todo | todo |
| movement-map-difficulty-tiers | DONE | resumed (interrupted once) | todo | todo |
| original-puzzle-mechanic-set | DONE | resumed (interrupted once) | todo | todo |

A run is DONE when `<case>/<config>/outputs/response.md` exists. Timings of interrupted runs only cover the resumed part.
