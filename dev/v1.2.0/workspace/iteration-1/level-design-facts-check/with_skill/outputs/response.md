## 1. Dan Taylor's ten principles of good level design

Dan Taylor (then at Square Enix Montreal) gave these in a GDC 2013 talk and wrote them up as a two-part Game Developer article, "Ten Principles of Good Level Design" (2013). He modelled them loosely on Dieter Rams's ten principles of good design. Every title starts with "Good level design…". The headings below come from the article, so cite the article rather than talk recaps; the recaps word some of them differently.

1. **Is fun to navigate.** Getting through the level should be effortless; interest comes from verticality, side paths and hidden areas, not from being lost.
2. **Does not rely on words to tell the story.** Let the space tell the story and leave a gap the player fills in. Taylor calls this a "broken circle": the gap shouldn't be too small or too big.
3. **Tells the player what to do, but not how to do it.** Make the goal clear (through its location, form, lighting and animation) and never force a single technique to reach it.
4. **Constantly teaches the player something new.** Every level brings in a new mechanic or puts a new spin on an old one.
5. **Is surprising.** Break the expected rhythm with at least one sharp jump in uncertainty per level.
6. **Empowers the player.** The player's actions should have a visible effect on the game world.
7. **Allows the player to control the difficulty.** Pace the main path for moderate skill and put harder optional challenges where players can see them, with the risk and reward shown through the level itself, not a difficulty menu.
8. **Is efficient.** Build modular encounters that chain together, and reuse spaces in both directions with a twist on the second pass (Halo 3's The Ark, which you cross again by tank).
9. **Creates emotion.** Start from the feeling you want and work back to the mechanics, space and narrative that create it.
10. **Is driven by your game's mechanics.** The level is "a gameplay delivery system." A space that exercises none of your verbs needs another job (rest, a reveal, story) or should be cut.

## 2. Flash limits for the lightning storm

These limits are from the Xbox Accessibility Guidelines (XAG 118) and WCAG 2.3.1 ("Three Flashes or Below Threshold"). Ofcom's broadcast guidelines, which the Harding test implements, follow the same thresholds.

| Test | Limit to respect |
|---|---|
| **What counts as a flash** | A pair of opposing luminance changes (bright then dark, or the reverse) of **10% or more** of relative luminance, where the darker state is below 0.8 relative luminance. |
| **Frequency** | **No more than 3 flashes in any one-second window.** Count every bright-dark pair, including the flicker inside a single strike. |
| **Area** | A flash is only a "general flash" if it covers about **20% or more of the screen** (XAG) or **25% of any 10° field of view** (WCAG; about 341×256 px at 1024×768). Full-screen lightning always meets this. |
| **Red** | A stricter rule applies if either state is **saturated red** (R/(R+G+B) ≥ 0.8). Keep lightning and its sky tint away from strong red. |
| **Patterns** | Lightning that lights up high-contrast stripes or grids (fences, grates, blinds, rain sheets) filling about 20% or more of the screen can fail the pattern test even without flashing fast. |
| **Duration** | Flashing that stays under the limits can still be a problem if it goes on for a long time (XAG 118). Don't run a constant strobe through a long storm. |

XAG's position is that "eliminating game content that can potentially cause photosensitive seizures is preferred over splash-screen warnings." A startup warning doesn't replace staying under these limits. Photosensitive epilepsy affects about 1 in 4,000 people.

**How to make a storm that passes**

- **Watch out for multi-pulse strikes.** Real lightning flickers 3 to 5 times in a fraction of a second, and one strike like that fails on its own. Use one main flash per strike, or keep the follow-up flickers under a 10% luminance change, and leave **at least about 1 s between strikes**. Don't let two strikes or a strike and an explosion land in the same second.
- **Lower the contrast, not the drama.** Brighten the sky and ambient light instead of blowing out to white, raise the storm's base exposure so the dark state isn't near black, and let thunder, rumble and a camera-shake option carry the impact. The more luminance change you remove, the more freedom you have on timing.
- **Keep it local.** A bolt lighting one part of the sky or a window is less risky than a full-screen white-out. Under the 20–25% area limit it doesn't count as a general flash at all.
- **Fix the sequences you script.** Avoid randomised strike timers in mandatory beats. Script the timing, or clamp the random interval to a minimum gap of 1 s or more.
- **Add a setting anyway.** A "reduce flashing" toggle that cuts lightning down to a soft sky glow costs little and helps players who are sensitive below the clinical thresholds. It's on top of staying under the limits, not instead of it.
- **Test the real frames.** Record captures of the storm, including the worst case (lightning plus muzzle flashes or explosions in a dark area), at your target resolutions and HDR settings, and run them through the **Harding FPA** test or an equivalent analyser before certification. Check again after the lighting or post-processing pass, because bloom and exposure changes can push a passing storm over the limit.

Sources: Taylor, "Ten Principles of Good Level Design," Parts 1 and 2 (Game Developer, 2013); Xbox Accessibility Guideline 118 (Photosensitivity); W3C, Understanding WCAG 2.3.1 Three Flashes or Below Threshold.
