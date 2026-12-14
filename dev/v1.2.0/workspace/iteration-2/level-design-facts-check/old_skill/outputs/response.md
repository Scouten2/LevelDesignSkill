## 1. Dan Taylor's Ten Principles of Good Level Design

Source: Dan Taylor (then at Square Enix Montreal), GDC 2013 talk, written up as the two-part Game Developer article "Ten Principles of Good Level Design" (2013). It is loosely modelled on Dieter Rams' ten principles of good design. Each principle completes the sentence "Good level design…". If you quote him on a slide, quote the article rather than talk recaps, because recaps often paraphrase the titles.

| # | Good level design… | One-line explanation |
|---|---|---|
| 1 | **is fun to navigate** | Basic progress should be effortless. Interest comes from verticality, side paths and hidden areas, and moving around should never fight the combat. |
| 2 | **does not rely on words to tell the story** | Let the space tell the story through set dressing and the player's own actions, and leave a gap the player closes themselves (Taylor calls this the "broken circle"). |
| 3 | **tells the player what to do, but not how to do it** | Make the objective unmistakable but leave the method open. Players should never be forced to use one technique. |
| 4 | **constantly teaches the player something new** | Every level introduces a mechanic or puts a new spin on an old one. |
| 5 | **is surprising** | Break the predictable rhythm with at least one sharp rise in uncertainty, and greybox the surprise early because it is the riskiest part. |
| 6 | **empowers the player** | Player actions must visibly change the game world. Don't make players do chores they could easily do in real life. |
| 7 | **allows the player to control the difficulty** | Pace the main path for moderate skill and offer optional harder routes, with the risk and the reward shown in the level's own visual language. Taylor prefers this to picking Easy/Medium/Hard up front. |
| 8 | **is efficient** | Build modular encounters that can be strung together, and reuse spaces in both directions with a key change on the second pass (for example, returning through Halo 3's The Ark by tank). |
| 9 | **creates emotion** | Start from the emotion you want and work back to the mechanics, the spatial metrics and the narrative devices. Even window height changes how a space feels. |
| 10 | **is driven by your game's mechanics** | The level is "a gameplay delivery system". A space that gives the player nothing to do needs another job, such as rest, a reveal or story, or it gets cut. |

Talk tip: #7 is the one most often misquoted online, so check it against the article, which is titled "allows the player to control the difficulty".

## 2. Flash limits for the lightning storm

The two references to design against are **Xbox Accessibility Guideline 118** (photosensitivity) and **WCAG 2.3.1** (three flashes or below threshold). Photosensitive epilepsy affects about 1 in 4,000 people. XAG 118 says that removing risky content is preferred over relying on a warning splash screen.

| Test | Limit |
|---|---|
| **What counts as a flash** | A pair of opposing luminance changes (brighter then darker, or the reverse) of **10% or more**, where the darker state is below 0.8 relative luminance. One lightning strike that brightens and then fades counts as one flash. |
| **Frequency** | **No more than 3 flashes in any one-second window**, measured as a sliding window rather than per clock second. Treat 3 as the hard ceiling and design for fewer. |
| **Area** | Only flashes covering about **20% or more of the screen** (XAG 118) count against the limit. WCAG uses 25% of any 10° visual field, about 341×256 px on a 1024×768 screen. A whole-screen flash always qualifies. |
| **Red** | Use a stricter test when either state is saturated red (R/(R+G+B) ≥ 0.8). Avoid red-tinted flashes. |
| **Patterns** | Large high-contrast stripes or grids (over 10% contrast, about 20% of the screen) also fail. Watch out for lightning lighting up a fence, a grate or rain streaks. |
| **Duration** | XAG 118 notes that lower-intensity flashing can still be a problem if it goes on for a long time, so a storm that flickers for the whole level is a risk even when each flash is mild. |

### What this means for a lightning storm

- **Real lightning flickers.** A single strike often has several return strokes in under a second. If your effect copies that with 4 or more pulses, one strike fails by itself. Cap each strike at 3 pulses or fewer, or blend the pulses into one swell.
- **Count across strikes, not per effect.** Two scripted strikes close together, or a strike plus a muzzle flash or explosion, add up inside the same one-second window. Put a minimum cooldown between strikes in the storm controller.
- **Dark scenes make it worse.** A night storm is close to the worst case, because a near-black screen going to near-white is the biggest possible luminance change. Ways to stay under the limits:
  - keep the full-screen flash below a 10% luminance change and carry the drama through sound, a brief sky-only flash or a slower bloom;
  - limit the bright area to the sky or a window, under about 20% of the screen;
  - stretch the fade-in and fade-out so the effect is no longer a sharp flash.
- **Don't rely on a settings toggle.** A "reduce flashing" option is good to offer as well, but the default must already pass, because a player can have a first seizure before they ever open the menu.
- **Gameplay should never need the flash.** If lightning reveals the path or an enemy, give the same information through a second channel, such as sound or a persistent light, so a toned-down flash doesn't hide anything the player needs.
- **Verify with a tool, not by eye.** Capture gameplay footage of the storm, including the worst-case moments (for example, a strike during combat in the darkest area), and run it through the **Harding FPA test** (which implements the UK broadcast regulator Ofcom's flash guidelines) or an equivalent analyser. Do this after the art and lighting pass, because post-processing, bloom and exposure can push an effect that passed in greybox over the limit.

One-line version for the slide: **no more than 3 flashes per second, a flash being a luminance change of 10% or more over about a fifth of the screen; no saturated-red flashes; no large high-contrast stripes; test the final build with Harding or equivalent.**

Sources: Taylor, "Ten Principles of Good Level Design" Parts 1–2, Game Developer (2013); Xbox Accessibility Guideline 118; W3C, Understanding WCAG 2.3.1. These are design guidelines, not legal or medical advice. If you ship in regions with broadcast-style rules, or your game has marketing trailers, check those requirements too.
