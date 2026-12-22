# From Good to Great: Choosing, Critiquing, Revising

Read when picking between concepts or versions, and when a level works but isn't special yet.

Contents: 1 Spread, then choose · 2 Comparing two versions · 3 The stranger's playthrough · 4 The critic · 5 Revising · 6 What usually needs fixing · 7 The feeling pass · 8 State file

> Sources: `SOURCES.md` §29. Agent versions of studio practices are adaptations that haven't been tested with human raters.

## 1. Spread, then choose

Rerunning the same prompt gives near-copies. Planned difference works: in one pass, name 6–8 directions that differ in the player's role, the rule of the space and the feeling, then write one short concept for each (`ideation.md` has lenses). First write down the two or three versions most designers would propose for this brief, and rule them out.

Drop what is broken or off-brief, then compare the rest in pairs. People and models are both poor at picking their own best idea and drift to the safe one, so choose for "which would players still talk about?" and carry two finalists far enough to see: a rough peak, a key view, one played beat. Working alone in one sitting, a page on each is enough if you write the peak minute by minute and what would make it fail; build both rough when the choice is close, or when the idea depends on how something feels in the hand.

If the user is there and the job is large, show them the finalists. Their pick is better evidence than any judge.

## 2. Comparing two versions

- Compare the thing itself: the running level, its pictures, a play trace, the grid. Never the pitch; judges favour polished prose and formatting.
- Ask one question: *which would a player remember and want to play again, and why?*
- Judge in both orders. If the answer flips, it's a tie.
- Use a fresh context that didn't make either version if you can.
- AI judges agree with people on about 55–73% of creative pairs. Treat a win as a hint.

## 3. The stranger's playthrough

Give a fresh agent the controls and pictures only: no code, plan, idea card or rubric. With `web_play.js`, use a `--blind` session. For a paper design, give it only what a player sees from each position, one position at a time.

> You're playing this level for the first time. You have the controls and what's on screen. Play in short moves and look after each. Keep a running diary: what you think you're supposed to do, what you try, what surprises you, where you're bored, lost or annoyed, when you'd have quit. Finish with the one moment you'd tell a friend about, or say there wasn't one. Don't grade it and don't suggest design changes.

What it's good for: missed cues, wrong beliefs, dead stretches, unclear goals, broken states. What it can't tell you: whether it's fun, or how hard it is for human hands.

## 4. The critic

After the diary, one critic who knows the brief and the bar (`great-levels.md` §3–4), not your reasons:

> You've shipped levels people still talk about, and this one has been called competent. Play or look at it. Name the three problems that most hold it back, worst first, in a player's words, each tied to a place and time in the level. Name the best moment and what would make it stronger. Say what you'd cut. No scores.

One pass, not a conversation. The first outside critique brings most of the gain.

**Without subagents** do both yourself: finish the version, write the state file, then reread only the brief and look at the level from the first frame before writing the diary. Call it self-review when you report.

## 5. Revising

1. Write down the two or three moments that must survive.
2. Take the worst problem. Find its cause by measuring or replaying before you edit.
3. Change one thing, predict its effect, replay the same route.
4. Compare with the previous version (§2). Keep the better one, which may be the older.
5. Stop after two or three rounds, or when a round brings no win. More rounds tend to add clutter and lose coherence.

Subtract first. Weak passes add a feature to each complaint; strong ones remove what made the problem.

## 6. What usually needs fixing

From 69 documented changes made to well-known levels after playtests (Valve-heavy sample), early versions were rarely short of ideas. They were unclear, overloaded, unfair or monotonous:

| Ask, in this order | Typical fix |
|---|---|
| Did they notice it? Did they understand it? (most common) | Move it to eye level or into the path; make it move, light it, let it act once in front of the player; go one step past what feels too obvious |
| Is it unfair, or a miss that felt like a hit? | Warn earlier; add a small refuge that turns a sudden death into a near miss |
| Is it doing too much? | Remove a mechanic, enemy type or prop; one lesson per room |
| Does the player do the exciting thing, or watch it? | Give the player the verb and the final blow |
| Was it taught too late, or beside something else? | Its own quiet moment, earlier |
| Is it monotonous? | Rearrange or cut; change the player's role, not the quantity |
| Did a happy accident happen? | Keep it and build on it |

Several of the biggest jumps came from changing the player's **role** rather than geometry: Alyx's Jeff once combat was removed, Portal's finale once it stopped being a harder puzzle.

Signs of an agent-made level: works only on the golden path; everything equally lit and equally important; every mechanic used once; props arranged in neat rows; text explaining what the space should show; an ending that is just the exit; effort at the start and thin by the end.

## 7. The feeling pass

Once it works, name the feeling the level should leave and make one pass that only adds or removes for that feeling. Half-Life 2's canals had art, path and beats and tested as monotonous until another group did a tension-only pass. Then plant two or three small things only curious players find, each a playful use of the level's idea.

Final look: take one thing away.

## 8. State file

For anything longer than a quick answer keep `level-notes/state.md` (template: `assets/level-state-template.md`). It survives context compaction and pauses, and hands over cleanly to another agent.
