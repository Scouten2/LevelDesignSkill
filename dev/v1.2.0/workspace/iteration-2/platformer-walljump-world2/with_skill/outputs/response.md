# World 2-1: "Dead Ends Are Doors"

**The idea.** World 1 taught the player two rules: a wall taller than your jump is the edge of the world, and a deep hole is somewhere you never go. In 2-1 those same pieces come back, and with the wall jump each one turns out to be a way forward. The level ends by climbing out of a dark cave into open sky.

**Signature moment:** *"There was a hole that looked exactly like a trap, the coins led into it, I jumped in on purpose, and the checkpoint was waiting at the bottom."*

There's one rule the player can rely on for the whole level: **every climbable slot is exactly 3 tiles wide.** Walls that block you are always 6 or more tiles tall, so they're clearly too high to jump (171% of your 3.5-tile jump). Spikes only appear on floors.

## The map (100 × 20 tiles, paste-ready)

Row 0 is the top. Coordinates below are `(col,row)` from the top-left, and `@`/`C` mark the player's lower tile (the feet).

```
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX-------------------------
X-------------XX-----------------XX---------------------XX---------------XX-------------------------
X-------------XX-----------------XX---------------------XX---------------XX-------------------------
X-------------XX-----------------XX---------------------XX---------------XX------o------------------
X-------------XX-----------------XX---------------------XX---------------XX--------------------F----
X-------------XX-----------------XX---------------------XX---------------XX--------XXXXXXXXXXXXXXXXX
X-------------XX-----------------XX---------------------XX---------------XX--------XXXXXXXXXXXXXXXXX
X-------------XX-----------------XX---XXXXXXXXXXXXXXX---XX---XXXXXXXXXX--XX---XX---XXXXXXXXXXXXXXXXX
X-------------XX-----------------XX---XXXXXXXXXXXXXXX---XX---XXXXXXXXXX--XX---XX---XXXXXXXXXXXXXXXXX
X-------------XX----------------------XXXXXXXXXXXXXXXo--XX---XXXXXXXXXX-------XX---XXXXXXXXXXXXXXXXX
X-------------XX----------------------XXXXXXXXXXXXXXX---XX---XXXXXXXXXX-------XX---XXXXXXXXXXXXXXXXX
X-------------XX-o------ooo-----------XXXXXXXXXXXXXXX-o-XX---XXXXXXXXXX-----o-XX---XXXXXXXXXXXXXXXXX
X-------------XX----------------------XXXXXXXXXXXXXXX--------XXXXXXXXXX-C-----XX---XXXXXXXXXXXXXXXXX
X-------------XX---XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXX--o-----XXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
X-------------XX---XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXX-C------XXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
X-------o-----XX-o-XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX-o-XX---XXXXXXXXXXXXXXXXX
X------o-o---------XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
X------------------XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
X--@---------------XXXXXXXXXXXXXXXX-o-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX^^^XX---XXXXXXXXXXXXXXXXX
```

**Key objects:** start @ (3,18) · checkpoint 1 (54,14), at the bottom of the pit · checkpoint 2 (72,12), on the step before the final shaft · flag F (95,4) · 15 coins · spikes ^ (75–77,19), the floor of the final shaft.

<details><summary>Same map with column ruler and row numbers (for reading, not pasting)</summary>

```
   0         1         2         3         4         5         6         7         8         9
   0123456789012345678901234567890123456789012345678901234567890123456789012345678901234567890123456789
00|XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX-------------------------
01|X-------------XX-----------------XX---------------------XX---------------XX-------------------------
02|X-------------XX-----------------XX---------------------XX---------------XX-------------------------
03|X-------------XX-----------------XX---------------------XX---------------XX------o------------------
04|X-------------XX-----------------XX---------------------XX---------------XX--------------------F----
05|X-------------XX-----------------XX---------------------XX---------------XX--------XXXXXXXXXXXXXXXXX
06|X-------------XX-----------------XX---------------------XX---------------XX--------XXXXXXXXXXXXXXXXX
07|X-------------XX-----------------XX---XXXXXXXXXXXXXXX---XX---XXXXXXXXXX--XX---XX---XXXXXXXXXXXXXXXXX
08|X-------------XX-----------------XX---XXXXXXXXXXXXXXX---XX---XXXXXXXXXX--XX---XX---XXXXXXXXXXXXXXXXX
09|X-------------XX----------------------XXXXXXXXXXXXXXXo--XX---XXXXXXXXXX-------XX---XXXXXXXXXXXXXXXXX
10|X-------------XX----------------------XXXXXXXXXXXXXXX---XX---XXXXXXXXXX-------XX---XXXXXXXXXXXXXXXXX
11|X-------------XX-o------ooo-----------XXXXXXXXXXXXXXX-o-XX---XXXXXXXXXX-----o-XX---XXXXXXXXXXXXXXXXX
12|X-------------XX----------------------XXXXXXXXXXXXXXX--------XXXXXXXXXX-C-----XX---XXXXXXXXXXXXXXXXX
13|X-------------XX---XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXX--o-----XXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
14|X-------------XX---XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXX-C------XXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
15|X-------o-----XX-o-XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX-o-XX---XXXXXXXXXXXXXXXXX
16|X------o-o---------XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
17|X------------------XXXXXXXXXXXXXXXX---XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
18|X--@---------------XXXXXXXXXXXXXXXX-o-XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX---XX---XXXXXXXXXXXXXXXXX
19|XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX^^^XX---XXXXXXXXXXXXXXXXX
```
</details>

## How it teaches: four beats

| Beat | Where | What happens | What's new | If you fail |
|---|---|---|---|---|
| **Learn: the wall that says no** | cols 14–34 | The flat start runs into a 6-tall cliff you can't jump. Beside it, a wall hangs from the ceiling with a 3-tall gap under it, which makes a 3-wide slot. Coins are stacked up the slot. Kick between the two walls and you're on top. | the wall jump itself | Nothing. You land back on the floor. No hazards anywhere in this beat. |
| **Develop: the broken wall** | cols 33–52 | From the clifftop, a 3-wide shaft rises to a second cliff 6 higher. The left wall has a 4-tall "window" in it, so you **run, jump in through the window, and start the wall jump in mid-air**. | starting from a running jump instead of the floor | You drop to the shaft floor, where there's a bonus coin, and wall-jump back up. It costs about 4 s. Missing is rewarded, not punished. |
| **Twist: the pit that isn't a trap** | cols 53–70 | A coin trail goes over the edge of the cliff into an 8-deep hole: World 1 grammar for "don't". You drop in. Checkpoint 1 is at the bottom. You walk under a hanging wall and climb a slot out the far side, back above where you started. | no new move. The player's *reading* of the space flips: drops are now two-way | No death is possible. There's a second slot on the left, so you can climb back up the way you came. |
| **Mastery: the spike chimney into daylight** | cols 71–99 | Checkpoint 2 sits on a step. The ceiling ends here and the sky opens. Jump through the window into a slot with **spikes on its floor** (combines the Develop entry with World 1's spikes), climb to a pillar top in the open air, then make one easy running jump (3 tiles across, 2 up) to the flag cliff. | the combination. Spikes are the only real threat in the level | Spikes or the final pit send you back to checkpoint 2, about 3–6 s away. |

**Pacing:** calm, learn, rest, develop, rest, twist, rest, peak, victory lap. A first clear should take about 60 s. Every rest is a flat clifftop of at least 10 tiles, with coins pointing at the next slot.

**Guidance (at least two cues per decision):**
- Learn: the cliff is clearly too tall to jump, and the coin column draws the zig-zag.
- Develop: the window in the wall, plus the coin row on the clifftop leading to it.
- Twist: the coin trail curving down into the hole, plus the checkpoint flag at the bottom. See camera note 2.
- Mastery: you can see the spike floor from the safe step, and daylight past the shaft.
- Finale: the flag is visible from the pillar top.

**Optional bits:** the coin on the Develop shaft floor (only reachable by falling or choosing to drop), and a high coin at (81,3) above the final pit for players who jump extra high from the pillar.

## Movement kit used, and one rule you didn't specify

I used your numbers as given: jump apex 3.5 tiles, running jump 5 tiles, hitbox 1×2, coyote time 6 frames (0.1 s at 60 fps).

You didn't say how the wall jump works, so I checked the level under both common versions:
- **A.** You can climb a single wall by kicking off and steering back (Mega Man X / Celeste style).
- **B.** The kick throws you away from the wall, so climbing needs two walls (a chimney). For B I also turned off mid-air steering, which is the strictest case.

The level is built so it works under **both**: every required climb is a two-wall slot.

**Checked by script, both versions:**
- The flag can be reached.
- **Without the wall jump, the level cannot be finished.** Each of the Learn and Develop sections also blocks a player who doesn't have the wall jump when tested on its own.
- All 15 coins and both checkpoints can be reached.
- There are no softlocks.
- No required jump uses more than 63% of your jump envelope. The hardest one is the final pillar-to-cliff jump under version B. Under version A, no required move uses more than 29%.
- A beat-chart check of rest, retry cost and checkpoint placement passed.

## Things to set up outside the tile map

1. **Wall-kick strength.** The check assumes a kick carries you across a 3-tile slot and gains at least 1–2 tiles of height. If your kick is weaker, test the Learn slot first, since it's the gym for the whole level. If it's too wide there, narrow every slot to 2 tiles together, so the one-width rule still holds. I haven't checked a 2-wide version, so re-run the check if you do this.
2. **Camera.** The Twist drop is 8 tiles and the step drop is 6. At 16 px tiles, a typical 180–216 px-tall view shows only about 11–13 rows. Add a downward look-ahead, or pan down for about 0.5 s when the player stands on the last 3 tiles of a ledge with a drop (cols 50–52 and 68–70), so the pit checkpoint is visible before the jump. Otherwise beat 3 becomes a blind leap of faith, which is the one thing it mustn't be.
3. **Unlock prompt.** If the wall-jump unlock has no on-screen button prompt, show the button once on the wall of the Learn slot (around col 16–18).
4. **Spikes stay on floors on purpose.** I tried spikes on the walls of the final shaft. They passed the basic check, but they failed when spike contact was modelled strictly (touching the side of a spike tile kills), because a 3-wide slot leaves no safe line. Spiked walls are a good 2-2 idea, in a 4-wide shaft.

## Playtest hypotheses (most important first)

1. **Players find the wall jump within 20 s of reaching the first cliff without reading text.** Watch for: repeated plain jumps at the cliff and backtracking left. If the median time is over 30 s, add a third coin higher in the slot, or the button prompt.
2. **Players jump into the Twist hole within 10 s of reaching the edge.** Hesitation is fine, since doubt is part of the moment. If they walk back left looking for another way, the camera look-down isn't working.
3. **Players say the pit was the best moment** when asked "what do you remember?" This is the signature check.
4. **Deaths cluster on the spike chimney, and everyone clears it within 3 tries.** If not, make the window 5 tall or move checkpoint 2 closer.
5. **The level feels short** (about 60 s). That's good for a teaching level. If it feels thin, add a second Develop slot (same width, enter from a lower ledge) in the space left before the 120-tile limit, not a taller shaft.

<details><summary>Verification details</summary>

- `grid_lint.py`: 100×20, rectangular, @=1, F=1, C=2. PASS.
- `platformer_reach.py --teaches wall_jump`:
  - Version A: goal reachable, easiest route's hardest move 28.6%, teaches PASS.
  - Version B: goal reachable, hardest move 63% (final jump, dx 3 / dh +2), teaches PASS.
  - Both: 15/15 coins, checkpoints (54,14) and (72,12) reached, no softlocks, no jumps over 90%.
  - Learn chunk (cols 0–30) and Develop chunk (cols 0–52) re-run separately: teaches PASS in both versions.
- `beat_lint.py`: all 8 checks PASS.
- Not modelled: acceleration/momentum, kick strength and wall-slide speed, corner correction, jump buffering, camera, real spike hitboxes.
- Not machine-checked: recovering from a fall into the final pit. The check found the pillar-to-cliff gap works as a slot near the top under version A, but a deep fall there is death.
</details>
