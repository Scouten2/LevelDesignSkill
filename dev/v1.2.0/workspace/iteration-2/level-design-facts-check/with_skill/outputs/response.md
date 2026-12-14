## 1. Dan Taylor's ten principles of good level design

These come from Dan Taylor, then at Square Enix Montreal. He gave them as a GDC 2013 talk and wrote them up in a two-part Game Developer article, "Ten Principles of Good Level Design" (2013). The idea was loosely modelled on Dieter Rams' ten principles of good design. Each one completes the sentence "Good level design…". For slides, quote the article; talk recaps online often reword the titles.

| # | Good level design… | One-line explanation |
|---|---|---|
| 1 | **is fun to navigate** | Getting through the level should take no effort; interest comes from verticality, side paths and hidden areas, and the player should only feel lost on purpose, with clues to find the way. |
| 2 | **does not rely on words to tell the story** | Let the space tell it (set dressing, staging, what the player does themselves) and leave a gap for the player to fill, neither too small nor too big. |
| 3 | **tells the player what to do, but not how to do it** | Make the goal clear and let the player pick the method; never force one technique. |
| 4 | **constantly teaches the player something new** | Every level introduces a mechanic or puts a new spin on an old one. |
| 5 | **is surprising** | Break the predictable tension-and-release curve with at least one sudden spike of uncertainty, and greybox it early because surprises are risky. |
| 6 | **empowers the player** | The player's actions should visibly change the game world, and the level shouldn't ask them to do chores that are easy in real life. |
| 7 | **allows the player to control the difficulty** | Pace the main path for moderate skill and offer optional harder routes whose risk and reward are visible in the level itself (e.g. Burnout Paradise's shortcuts), rather than relying only on an up-front Easy/Normal/Hard choice. |
| 8 | **is efficient** | Build modular, mechanic-driven encounters that chain together, and reuse spaces in both directions with a change on the second pass (Halo 3's The Ark, which you return through in a tank). |
| 9 | **creates emotion** | Start from the emotion you want and work back to the mechanics, spatial metrics and narrative tools that produce it. |
| 10 | **is driven by your game's mechanics** | The level is "a gameplay delivery system": every space should exercise the player's verbs, or have another clear job such as rest, reveal or story. |

## 2. Flash limits for the lightning storm

The limits come from WCAG 2.3.1 ("Three Flashes or Below Threshold") and the Xbox Accessibility Guidelines (XAG 118, Photosensitivity). Broadcast rules (Ofcom) and the Harding test use the same model. Photosensitive epilepsy affects about 1 in 4,000 people. XAG says it is better to remove risky flashing than to rely on a warning screen, so a "this game contains flashing lights" splash screen does not meet the requirement on its own.

**What counts as a flash:** a pair of opposite changes in brightness (up then down) of **10% or more** of relative luminance, where the darker state is below 0.8 relative luminance. A night scene that goes white for a moment and then back to dark is one flash. Night-time lightning nearly always meets this test, so the limits below apply.

**You fail if all of these are true at once:**

| Limit | Threshold |
|---|---|
| Frequency | **More than 3 flashes in any 1-second window.** Use a sliding window, not fixed one-second blocks. |
| Area | The flashing covers about **20% or more of the screen** (XAG), or 25% of any 10° patch of the field of view (WCAG; about 341×256 px at 1024×768). A full-screen white-out always exceeds this. |
| Red flashes | Stricter. Avoid flashes to or from saturated red, where R/(R+G+B) ≥ 0.8. This matters if your storm uses red emergency lighting. |
| Duration | Long runs of flashing at lower intensity can still fail (XAG). A storm that flickers for minutes needs checking even if each burst is mild. |
| Patterns | High-contrast stripes or grids over about 20% of the screen also fail. Watch rain lit by lightning, fences and grates. |

**What this means for a lightning effect:**

- **Count each stroke, not each "bolt".** Real lightning flickers 2–5 times within a fraction of a second. One bolt with four rapid pulses already breaks the 3-per-second limit. Limit each strike to 3 or fewer bright pulses in any one-second window, counting the gaps between strikes too.
- **Space strikes apart.** Two quick strikes back to back can add up to more than 3 flashes in one second. Put a minimum gap between scripted and random strikes, and make sure the random system can't stack them.
- **If you need more than 3 per second, reduce the flash.** Either keep the brightness change under 10% (a soft ambient lift instead of a white-out) or keep the bright area under the 20% threshold (the bolt and the area it lights, not the whole screen). Fading the light back down slowly also makes each flash softer.
- **Every source in the scene adds to the count.** Lightning plus muzzle flashes in a dark room plus a strobing alarm all count together when you test the screen.
- **Offer a reduced-flash setting anyway.** A toggle that softens or caps the brightness change is a cheap extra. Treat it as a bonus on top of meeting the limits by default, not a replacement for them.
- **Test the captured footage, not the design doc.** Run the Harding FPA test (it implements the Ofcom guidance) or an equivalent analyser on gameplay recordings after lighting and post-processing are final, at the brightest display settings you ship. Exposure, bloom and auto-exposure often make flashes stronger than they were authored. Any flash on the mandatory path that fails should block release.

Quick slide version: **no more than 3 flashes per second, a flash is a 10%+ brightness change, the limits apply once it covers about 20% of the screen, be stricter with red, and test the real footage.**
