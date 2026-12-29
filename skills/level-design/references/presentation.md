# Presentation: Making a Level Look, Sound and Feel Like Something

Read when you build anything a player will see or hear, and when a design has to tell artists what the level should feel like.

Contents: 1 Order of work · 2 Look with no art assets · 3 Composing a view · 4 Colour script · 5 Movement and feedback · 6 Sound · 7 Staging the peak · 8 Checking your screenshots

> Tags: **[measured]** = study. **[default]** = starting value chosen for this skill; tune by eye. Untagged = developer or practitioner statement. Sources: `SOURCES.md` §29.

Atmosphere is the reason critics give most for loving a level, and "ugly" is among the strongest predictors of a low review. Polish won't save weak play: decorative effects raise visual appeal and little else [measured]. Get the play right in grey, then give this real time.

## 1. Order of work

Bring everything to about half finished before finishing any one thing, in this order: overall light and mood → the route → encounters and interactables → the peak → detail. Later passes must not undo earlier ones. Expect pacing to stretch once a space is worth looking at, so replay after this pass.

## 2. Look with no art assets

Minimal games look good because a few strict limits hold everywhere. INSIDE's early scenes were "literally just fog + silhouettes".

| Element | Start here [default] |
|---|---|
| Palette | 3 value groups (dark, middle, light) of 1–2 related hues |
| Accent | One reserved colour, on things that matter now, under ~5% of the frame |
| Key light | One direction, 20–45° up, from the side of the main path so forms have a lit and a shadow face |
| Ambient | Tinted sky colour opposite in warmth to the key; never pure grey |
| Fog | Coloured like the horizon, starting past the play space, capped at 80–90% so bright things bleed through |
| Glow | Only the goal, lights and sky. A wide soft glow for mist, a separate tight one for sources |
| Grounding | A soft shadow or dark blob under every character and object |
| Edges | Bevels, trims, slight size variation: without textures, edges carry the light |
| Motion | One wind value driving particles, cloth, water and plants together |
| Finish | Dither or fine grain, or dark gradients will band |

In 2D canvas the same limits apply: parallax layers that lighten with distance, a lit rim on silhouettes, a light that really reveals. Draw the character as a clear silhouette with squash, anticipation and a readable face or scarf; a coloured rectangle reads as unfinished.

Colours have no dependable universal meaning, so teach the accent's meaning inside the level and never break it.

## 3. Composing a view

For each view that matters (opening, each reveal, the peak, the ending) write a **view card**, then render from exactly that spot:

`where the player stands · what funnels them there · dark foreground frame · the one dominant thing · quiet background · the one thing that moves · what play it promises`

- Narrow the player through a tight space first; it fixes the angle and makes the open space feel larger.
- One dominant per view. If two things compete, shrink, darken or still one of them.
- Three depth layers. Known-size objects (a door, a figure) at several distances make vastness readable; perceived scale is what produces awe [measured].
- Light the background behind silhouettes rather than the front of things.
- Give each light a visible reason: a lamp, a window, a fire.
- Exits brighter than side paths. Ground darker than walls, walls quieter than objects.

## 4. Colour script

One small swatch row per beat, in order, before you light anything: dominant colour, value (dark or light), warmth, how much accent. Neighbouring beats must differ, and the peak should be the row nobody could confuse with another. Journey's colours follow the emotion of each stage, not the realism of the place.

## 5. Movement and feedback

- **Curiosity** was the strongest predictor of enjoyment and the only predictor of play time in a study of 1,699 players, ahead of effects [measured]. Something to wonder about around the next corner beats more particles.
- Medium feedback beats none and beats extreme; both ends lowered play time and motivation (N = 3,018) [measured]. Feedback tied to *success* helps; amplifying everything can hurt (N = 1,699) [measured].
- Rank events. Routine actions get one small response, successes two or three channels, and only the peak gets everything.
- Spend most of it on the *world* answering the player: lamps waking, birds lifting, dust, marks that stay. If the world ignores the player, the player stops caring.
- Never hide the next landing, threat or exit behind an effect. Offer reduced shake and flash.
- Player movement is the feature players touch most. Before level polish, tune acceleration, jump arc, coyote time, input buffering and camera follow until moving through an empty room is pleasant.
- Camera: look ahead of movement, ease rather than snap, widen for vistas, tighten for tension. In 3D, test it in corners, in tight shafts and at every launch or fast rise: the player stays whole in frame, walls and pillars don't fill it, and the next goal is visible at the top.

## 6. Sound

Music raises immersion (N = 60; whether it raises enjoyment was unclear); making it adaptive adds a small gain; calm, unobtrusive music helped immersion and control more than fast music [measured]. A silent level reads as unfinished.

Minimum plan [default]: an ambient bed per area; one loop in 3–4 synced layers that follow level state (explore, tension, peak, release), crossfading over a bar or two; a discovery sting and a completion sting; footsteps and a sound for each player verb; and one near-silence just before the peak. Pitch interactables to the music's key so success sounds musical.

With code only (WebAudio): sine or triangle tones with slow attack for pads, filtered noise for wind and water, short decaying partials for bells and lamps, a generated reverb tail. Start audio on the first input, keep the master gain modest, add a mute key.

## 7. Staging the peak

One major set piece per level and at most two minor ones. An Uncharted designer called stacking a dozen into one game "a big flaw".

1. **Promise**: show the place, thing or threat from afar in the first fifth.
2. **Teach**: use its rule safely once.
3. **Escalate**: 2–3 returns, each changing the situation rather than the count.
4. **Low**: take away light, speed, music or safety. Journey's ending only worked once the low went lower.
5. **Breath**: a short, quiet, narrow stretch.
6. **Peak**: open space, full light and sound, the player's best ability, and the player in control. Journey's summit became free movement instead of a rail.
7. **Release**: a calm place that looks back over the route, or lets the player keep playing with what they earned.

Three ways a good peak gets wasted, all seen in finished builds:

- **It happens where the player isn't looking.** The world changed while they stood in a closed tower, and they walked out into the result. The player must see the change begin, from the act that caused it: put the trigger where the view is, or turn the wall into a window. Play it from the player's camera and ask a stranger what just happened.
- **Something hurries them past it.** A hidden timer on the most beautiful room makes people run through it. Let the wonder last until they choose to leave.
- **The stretches between are empty.** One great image over a grey, sparse middle loses to a steady, rich world. Give every crossing its own life (something moving, lit, inhabited or findable) and its own small use of the idea.

If places can be reached out of order, an early visit still has to give something: a view, a clue, a change the player keeps. "Come back later" in a dark dead end reads as a mistake.

Take the average seriously too: in one small VR-film study the average mattered at least as much as the peak, and the ending alone didn't predict how pleasant people remembered it [measured, 40 people]. Fix the dullest minute before polishing the ending, and don't end on a difficulty spike unless you want the level remembered as hard.

## 8. Checking your screenshots

Take: the first view, every decision point, every view card, the peak before and during, the ending, and a player-height shot every few seconds of the route. `scripts/web_play.js` builds a contact sheet with colour, grey and blurred copies. Look at each picture and ask:

- **Blurred copy:** can I name the one dominant thing? Is it the thing the player needs?
- **Grey copy:** are there three clear value groups, or one flat tone or speckle? Do player, threats and exits still separate?
- **"Where would I go?"** Answer from the picture alone. Does it match the plan?
- **Scale:** do doors, steps and rails fit the character?
- **Contact:** does anything float, sink or lack a shadow?
- **Emptiness and clutter:** is over a third of the frame featureless with no purpose? Is the busiest area somewhere other than the focus?
- **Repetition:** three or more identical things at the same size, spacing and rotation without a rhythm?
- **Motion:** does anything in the world move by itself?
- **Sheet as a whole:** can I tell the areas apart, and does the peak stand out?

Vision is unreliable for small overlaps, precise scale and before/after differences, so check collisions, gaps and sizes in code.
