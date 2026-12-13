# LLMs and AI agents designing game levels (2023-2026): failure modes and methods that measurably helped

Scope note: about 15 searches and fetches. Numbers below come only from pages I fetched. Where I only saw an abstract or a search snippet, I say so. Several well-known works (MarioGPT numbers, Word2World numbers, QDAIF, OMNI-EPIC, Meincke et al. figures) I could only see at abstract level, so they are listed under Gaps rather than given invented figures.

## Q1. Failure modes measured in LLM-generated levels, puzzles and maps

### Takeaway
The measured failures repeat across studies. Raw generation is often unplayable or unsolvable: playability is roughly 50-60% for fine-tuned GPT-2 Sokoban, and only 0-7% of games are fully solvable for one-shot GPT-4o PuzzleScript. With little data, outputs are near-copies of the training set. Models can follow coarse layout controls (amount of empty space) but not difficulty controls (solution length). When asked for harder levels, they make levels bigger and more cluttered rather than deeper. Outputs collapse to a few typical answers, within one model and across different models.

### Cited Findings
- **Memorization vs. playability trade-off, Sokoban (Todd et al., FDG 2023).** A level counted as novel if its edit distance to every training level was above k=5. The score is the diversity of levels that are both novel and playable.
  - GPT-2 trained on 100% of Boxoban: novelty 0.97, playability 0.54, score 0.53.
  - On 0.1% of Boxoban: novelty 0.00, playability 0.80, score 0.01. Higher playability came from copying, so almost no levels were new.
  - On 1%: novelty 0.10, playability 0.66. On 10%: novelty 0.90, playability 0.55.
  - GPT-3 Davinci fine-tuned on Microban (a small set of famous levels): novelty 0.09, playability 0.88, score 0.01. The model mostly reproduced known levels.
  - With flip and rotate augmentation: novelty 0.70, playability 0.93, score 0.51.
  — [Todd et al. 2023, arXiv 2302.05817v2](https://arxiv.org/html/2302.05817v2)
- **Controls (Todd et al. 2023).** Prompting for the proportion of empty space reached accuracy 1.00. Prompting for solution length (tolerance 5) reached only 0.17. With both controls at once, accuracy was 0.03. The paper says the model "is able to adhere to the empty space controls, but not the solution length controls." In other words, it could follow layout controls but not difficulty controls. — [Todd et al. 2023](https://arxiv.org/html/2302.05817v2)
- **Todd et al. on copying.** The paper flags "the possibility of LLMs copying published game levels." It shows a nearest-neighbour example but measures no copying rate. — [Todd et al. 2023](https://arxiv.org/html/2302.05817v2)
- **Unsolvable or trivial puzzles from a frontier model (ScriptDoctor, 2025).** GPT-4o writing PuzzleScript games:
  - Zero-shot: 30% compiled, 0% had any solvable level, 0% had all levels solvable.
  - Best few-shot setup: 80% compiled, 55% had a solvable level, 5% were fully solvable.
  - By model (few-shot): GPT-4o 67/40/7%, o1 87/67/7%, o3-mini 93/47/20% (compile / any-solvable / all-solvable). Reasoning models helped, but most games still had at least one unsolvable level.
  — [Earle et al., ScriptDoctor, arXiv 2506.06524](https://arxiv.org/html/2506.06524v1)
- **"Harder = bigger" (ScriptDoctor).** "Often, ScriptDoctor outputs levels that admit overly short solutions". When asked to make levels more complex, the model often only stretched layouts or added scattered obstacles. — [ScriptDoctor](https://arxiv.org/html/2506.06524v1)
- **Broken mechanics can pass as solvable (ScriptDoctor).** The most complex games were sometimes solvable "in spite of or even as a result of their broken mechanics." Solvability alone can therefore hide design that does not match intent. The authors also say LLMs without fine-tuning struggle with spatial reasoning for levels. — [ScriptDoctor](https://arxiv.org/html/2506.06524v1)
- **Fixation and metric gaming (ChatGPT4PCG 1 to 2, IEEE CoG 2024).** The second competition added a diversity metric because the first edition's metrics "were easily exploited through the generation of the same structures for each target character." Diversity was scored as the mean cosine distance between structures generated across trials.
  - Top 2023 prompts used "data store and retrieval" prompting: stored, fixed build commands for each character. When diversity was penalized, one such team (dereventsolve) dropped "from the second rank to twelfth."
  - "the majority of prompts are unable to generate a response in the correct format," which scored zero for those trials.
  — [ChatGPT4PCG 2, arXiv 2403.02610](https://arxiv.org/html/2403.02610v1)
- **Interface shape matters (ChatGPT4PCG 2).** With the drop function `drop_block(block_type: str, x_position: int)`, the normalized score was 69.75, ranked first. The original `ab_drop(x, y)` scored 0. Zero-shot with a multi-turn conversation ranked first (46.54). Plain zero-shot ranked last (0.16). — [ChatGPT4PCG 2](https://arxiv.org/html/2403.02610v1)
- **Homogeneity across LLMs (Wenger and Kenett, Jan 2025).** Population-level variability (higher means more varied), LLMs vs. ~102 humans:
  - AUT: 0.459 vs. 0.738. FF: 0.534 vs. 0.835. DAT: 0.665 vs. 0.819. All significant (for example, AUT p = 3.9e-80).
  - Individual originality was similar or higher for LLMs (AUT 0.711 vs. 0.696).
  - "LLM responses are much more similar to other LLM responses than human responses are to each other."
  — [arXiv 2501.19361](https://arxiv.org/html/2501.19361v1)
- **"Be creative" prompts barely help (Wenger and Kenett).** On AUT, a "very creative" system prompt raised variability from 0.459 to 0.576, still well below the human 0.738. The authors: "the system prompt does not substantially improve LLM response variability." — [arXiv 2501.19361](https://arxiv.org/html/2501.19361v1)
- **Artificial Hivemind (Jiang et al., NeurIPS 2025).** Reports "intra-model repetition" (one model keeps giving similar answers) and stronger "inter-model homogeneity" on open-ended prompts (INFINITY-CHAT dataset; 31,250 human annotations). Seen via a search snippet only. — [Verbalized Sampling / related listing](https://arxiv.org/html/2510.01171v1) (Hivemind paper itself not fetched)
- **Mode collapse cause (Zhang et al., Verbalized Sampling, 2025).** Attributes mode collapse to "typicality bias" in human preference data. Seen via a search snippet. — [arXiv 2510.01171](https://arxiv.org/html/2510.01171v1)
- **3D levels still produce unplayable output even with repair.** A database-driven LLM pipeline for multi-floor 3D key-and-lock levels still reported some unplayable levels, which the authors attribute to imperfect constraint solving and repair heuristics. Seen via a search summary only. — [arXiv 2508.18533](https://arxiv.org/pdf/2508.18533)

### Inferences
- Five failures recur: invalid or unsolvable output; trivial solutions (short solutions); difficulty faked by size or clutter; copying when the "data" is a few famous examples; and collapse onto one typical answer.
- Asking for "harder" or "more creative" is weak. Difficulty must be checked with a solver, and diversity must be enforced structurally, not by wording.
- Copying risk is highest when the agent anchors on a small set of famous examples, as with Microban (novelty 0.09). An agent that shows the model "classic levels" as references is in the same low-data regime.
- Getting the output format right is a major failure point on its own (ChatGPT4PCG). Strict schemas and a validator should come before any quality judgement.

### Gaps
- Todd et al. ran a temperature/top-p sweep but report no sensitivity values.
- I found no study that measures how often frontier chat models (Claude, GPT-5, Gemini 2.5/3) reproduce famous levels verbatim. Copying is raised as a concern (Todd 2023; ScriptDoctor) but not quantified for frontier models.
- The existing skill's 2026 "fixation study" was not re-located in this pass.

## Q2. Methods that measurably improved validity, quality, novelty or diversity

### Takeaway
The gains with numbers behind them come from four sources:
- External validators (compiler, BFS solver) in a bounded repair loop with few-shot examples. GPT-4o went from 0% to 55% of games with a solvable level.
- Reasoning models: o3-mini reached 20% fully solvable games vs. 7% for GPT-4o.
- Shaping the interface and output schema, plus multi-turn prompting.
- Augmentation and variation of the reference examples. Flip+rotate took novelty from 0.09 to 0.70 at playability 0.93.

For diversity, quality-diversity archives with LLM mutation and simulated-agent fitness beat LLM- or random-guided selection. Verbalized sampling and chain-of-thought idea generation raise diversity. Persona/"be creative" prompts do little.

### Cited Findings
- **Solver and compiler in the loop (ScriptDoctor).**
  - The loop: generate code, compile, run BFS on every level (cap 1M nodes), and require each level's solution to be longer than 10 moves. If the game fails, send the LLM its previous code, compiler errors, solver results and grammar (Lark) syntax errors.
  - Up to 10 attempts per game.
  - Few-shot human examples took GPT-4o from 30/0/0% to 80/55/5% (compile / any-solvable / all-solvable).
  - Context length showed diminishing returns beyond ~30k tokens. At 30k: 100% compiled, 80% had a solvable level.
  - No with-vs-without-feedback ablation was reported.
  — [ScriptDoctor](https://arxiv.org/html/2506.06524v1)
- **Minimum-solution-length gate.** ScriptDoctor counts a game as successful only if every level needs more than 10 moves. It also logs BFS nodes explored as a complexity signal, which varies widely (o1: 22,771 ± 84,485 nodes). — [ScriptDoctor](https://arxiv.org/html/2506.06524v1)
- **Data augmentation and variety of examples (Todd et al.).** Flip+rotate on Microban raised GPT-3 novelty from 0.09 to 0.70 and score from 0.01 to 0.51, with playability 0.93. Score also rises sharply with dataset size (0.01 at 0.1%, 0.53 at 100% Boxoban). — [Todd et al. 2023](https://arxiv.org/html/2302.05817v2)
- **Few-shot and retrieval prompting top the 2023 prompts (ChatGPT4PCG 2 re-scoring).** Top entries used data-store/retrieval or few-shot prompting. Retrieval invited sameness and was penalized once diversity was scored. Function-signature design and multi-turn conversation had the largest effects (see Q1). — [ChatGPT4PCG 2](https://arxiv.org/html/2403.02610v1)
- **Quality-diversity with LLM operators (MORTAR, arXiv 2601.00105, Jan 2026).**
  - Setup: a MAP-Elites archive of game mechanics (13×13 bins: mechanic type × code complexity). GPT-4o-mini does mutation, "diversity mutation" (shown three mechanics and asked for a behaviourally distinct one), and crossover.
  - Validity gate: an MCTS agent must complete a static test.
  - Fitness is skill-based ordering. Five agents of different strength play each game (MCTS with 100k, 10k and 1k rollouts, random, no-op). Kendall's τ measures whether stronger agents win more (τ = −1 means unplayable).
  - Results, MCTS-based selection vs. LLM selection vs. random selection: QD score 31.18 vs. 17.64 vs. 9.86; mean CITS 0.20 vs. 0.13 vs. 0.06.
  - Small user study (n=10): preferences matched τ for some pairs but not all. HeroHunt (τ 0.3) was preferred over MagneticProwess (τ 0.6).
  — [MORTAR](https://arxiv.org/html/2601.00105v1)
- **GAVEL (2024).** Uses a fine-tuned code LLM as the MAP-Elites mutation operator for Ludii board-game rules, with automatic fitness metrics and game "concepts" for novelty. Compared against sampling baselines and direct GPT-4o sampling. Seen at search level only, no numbers extracted. — [arXiv 2407.09388](https://arxiv.org/html/2407.09388v2)
- **MarioGPT + novelty search (2023).** According to the abstract, MarioGPT "can be text-prompted for controllable level generation" and "combined with novelty search it enables the generation of diverse levels with varying play-style dynamics." No numbers extracted. — [arXiv 2302.05981](https://arxiv.org/abs/2302.05981)
- **LLMs as in-context QD generators (2024).** The LLM is shown the current MAP-Elites archive and asked to propose new solutions, rather than mutating one elite at a time. Seen at search level. — [arXiv 2404.15794](https://arxiv.org/pdf/2404.15794)
- **Verbalized Sampling (2025).** Ask for several responses with their probabilities, which pulls the model away from the single typical answer. In creative writing it raised diversity 1.6-2.1× over direct prompting, and more capable models benefited more. Figures from a search snippet of the abstract. — [arXiv 2510.01171](https://arxiv.org/html/2510.01171v1)
- **Chain-of-thought brainstorming (Meincke et al. 2024).** GPT-4 ideas from plain prompts were less diverse than ideas from human groups. "Prompt engineering substantially improved the diversity". CoT gave the most diverse ideas, approaching human groups, and the most unique ideas. Abstract level only. — [arXiv 2402.01727](https://arxiv.org/abs/2402.01727)
- **Persona/creativity system prompts: small effect.** Variability went from 0.459 to 0.576, against a human level of 0.738 (see Q1). — [arXiv 2501.19361](https://arxiv.org/html/2501.19361v1)
- **Word2World (2024).** LLMs write a story, extract characters and tiles, and place tiles to make playable worlds. No fine-tuning. Includes "a thorough ablation study to validate each step." Abstract only, no numbers extracted. — [arXiv 2405.06686](https://arxiv.org/abs/2405.06686)

### Inferences (each with how an agent applies it)
1. **Validator-gated repair loop, bounded.** Generate, parse against a strict schema, run the solver, and feed back the exact errors. Cap at about 5-10 rounds, then discard and regenerate.
   *Agent:* write the level as a grid or JSON, run the skill's checker scripts (grid puzzle solver, reachability, lock-and-key), and paste the failures verbatim into the next revision. Never present an unchecked level as solvable.
2. **Difficulty from solver metrics, not size.** Gate on minimum solution length, and score with nodes expanded, number of dead-end states, branching factor, and the share of moves that look locally wrong (moves away from the goal).
   *Agent:* when the user asks for harder, require a metric to increase at the same or smaller footprint. Reject any revision where only the area or obstacle count went up.
3. **Generate many, filter, keep an archive.** Produce N candidates, discard invalid ones, and bin the rest on two explicit axes (for example, mechanic used × solution length, or route count × verticality). Keep the best one per bin.
   *Agent:* run a small MAP-Elites loop in Python. The LLM proposes mutations, and the scripts compute the bin and fitness.
4. **Skill-ordering playtest as a fitness check.** A good level should be won more often by stronger agents than by weak ones: compare a full search, a depth-limited search, and a random player.
   *Agent:* run BFS, a greedy/limited agent and a random walk. Flag levels where random play wins (too easy), or where the limited agent matches the full search (no depth).
5. **Diversity by structure, not adjectives.** Use verbalized sampling ("give 5 distinct concepts with estimated probability; include low-probability ones"). Brainstorm with chain of thought, then select. Name the diversity axes explicitly. Check novelty against an archive with edit distance (Todd's k=5 threshold is a usable default for small grids).
   *Agent:* before building, list 5-10 concepts across stated axes, pick the least typical one that is still valid, and reject candidates within edit distance k of an earlier one or of a known classic level.
6. **Avoid anchoring on famous levels.** Small reference sets lead to copying (Microban: novelty 0.09). Vary or transform references (flip and rotate raised novelty to 0.70), or describe principles rather than pasting classic layouts.
   *Agent:* do not paste famous levels as templates. If references are used, transform them, then check the output is distant from them.
7. **Design the action interface.** A typed, minimal build API (`drop_block(block_type, x)`) outperformed `ab_drop(x,y)` by a wide margin.
   *Agent:* generate levels through small helper functions or a constrained DSL that the scripts validate, rather than free-form ASCII.
8. **Prefer reasoning-capable models or modes for spatial and solvable design.** o3-mini reached 20% fully solvable games vs. 7% for GPT-4o, with the same scaffolding.

### Gaps
- No fetched paper isolates the gain from solver feedback alone (ScriptDoctor has no ablation).
- I did not obtain the exact numbers for QDAIF, OMNI / OMNI-EPIC, LLMatic or "LLMs as Evolution Strategies", or MarioGPT's A* playability rate. These need verification before citing figures.
- Meincke et al.'s cosine-similarity numbers and Verbalized Sampling's game-specific results (if any) were not read in full.

## Q3. LLM/agent playtesting, critics, and 2025-2026 frontier-model results and benchmarks

### Takeaway
Agent playtesting is now built into 2025-2026 game-dev benchmarks, but it does not reliably match human preference. In 3D GameDev Arena (Nov 2026), agent playtesting ranked kimi-k3 well above glm-5.3, while humans preferred glm-5.3. In MORTAR, the agent-based τ metric only partly agreed with users. Even the best coding-agent configurations score only about 55-70/100 on functional and playability measures. Debugging by running the full game in the browser correlated with better outcomes than unit-test-heavy debugging.

### Cited Findings
- **3D GameDev Arena (arXiv 2611.24073, late Nov 2026): setup.** 108 from-scratch 3D browser game tasks across 14 genres. Scored by functional tests, agent playtesting (3D presentation, playability) and blind human preference (Bradley-Terry). Results:

  | Configuration | Functional | Presentation | Playability | BT score |
  |---|---|---|---|---|
  | codex-gpt-6.1-sol | 64.7 | 57.8 | 68.4 | 69.11 |
  | codex-gpt-6-astra | 59.4 | 58.5 | 69.5 | 69.24 |
  | kimi-k3 | 59.8 | 42.3 | 64.9 | 25.86 |
  | zcode-glm-5.3 | 51.2 | 23.5 | 54.9 | 35.78 |

  Claude was not among the evaluated configurations. — [arXiv 2611.24073](https://arxiv.org/html/2611.24073v1)
- **Agent playtesting vs. human players (3D GameDev Arena).** Agent playtesting "ranks kimi-k3 well above glm-5.3, and players do not." Functional scores also miss what humans prefer: 59.4 vs. 59.8 functional, but BT score 69.24 vs. 25.86. — [arXiv 2611.24073](https://arxiv.org/html/2611.24073v1)
- **Which debugging helps (3D GameDev Arena).** Builds that became playable used 20-30% fewer tool calls than builds that stalled. Codex configurations spent about 90% of debugging on full builds and live browser checks. Kimi-k3 spent 63.5% on type checks and unit tests, and scored far lower with humans. Other failures: very large codebases (glm median 13,824 lines) where later edits broke earlier features, weak 3D control feel, and poor asset integration. — [arXiv 2611.24073](https://arxiv.org/html/2611.24073v1)
- **3AGameFactory-GameBench (arXiv 2612.01413, Dec 2026).** Splits game production into construction, assets, and playtesting-with-refinement. The playtest checks cover mechanic completeness, "gameness", debugging and game feel. Search summary only, no numbers. — [arXiv 2612.01413](https://arxiv.org/abs/2612.01413)
- **GVGAI-LLM (Aug 2025).** 118-game engine with procedurally generated games and levels. Evaluates LLM agents as players (win rate, step efficiency, "meaningful step ratio"). It measures playing, not designing. — [arXiv 2508.08501](https://arxiv.org/pdf/2508.08501)
- **MORTAR user study.** τ (skill ordering) agreed with user preference in some pairs and disagreed in others (HeroHunt τ 0.3 was preferred over MagneticProwess τ 0.6; n=10). — [MORTAR](https://arxiv.org/html/2601.00105v1)

### Inferences (how an agent applies them)
- **Treat simulated playtesting as a filter, not a verdict.** Use solvers and bots to reject broken or trivial levels and to rank difficulty. Do not claim a level is fun from agent play. Hand the user a short human playtest checklist, and say clearly that fun is unverified.
  *Agent:* report solver metrics plus "needs human playtest for feel/fun".
- **Debug by running the real thing.** In engine work, build and run the level in the engine or browser after each change, rather than relying on unit or type checks. Keep changes small so later edits do not silently break earlier features.
- **LLM critics with rubrics and multiple perspectives.** No fetched 2023-2026 paper gave a measured gain for rubric or ensemble critics in level design. If used, ground every critique in a computed metric or a specific tile or coordinate, so the critic cannot simply approve.

### Gaps
- I found no benchmark that scores LLM-designed levels specifically for fun against human ratings in 2025-2026, and no Claude, GPT-5 or Gemini 2.5/3 level-design results in the papers I fetched. 3D GameDev Arena tests GPT-6.x, Kimi K3 and GLM-5.3 harnesses. These are very recent preprints and not peer reviewed.
- I could not verify the named items "GameDevBench", "Puzzle Studio", AI game jams, the GameGPT study, LLM-generated Baba Is You levels, or ARC-style puzzle creation in this pass. ("Baba Is AI" is a solving benchmark, not a generation one, and was not fetched.)
- No measured result was found for LLM self-critique or reflection improving level quality, separate from external-validator feedback.
- No 2023-2026 human evaluation comparing LLM-designed levels with human-designed levels was located in this pass.
