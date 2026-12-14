# TURNOVER: a loop-drawing grid puzzle

**The idea:** you don't push anything. You walk around with a ball of twine tied to a post. When you walk a closed loop and come back to that post, the ground inside the loop **turns over**: hedges sink into lawn, and lawn grows up into hedge. Every puzzle comes down to choosing what to enclose, and the trap is that whatever you enclose flips, including the floor you were relying on.

**The moment players will tell friends about (Level 5):** *"I was stuck in this hedge garden with the exit one bush away and no room to loop around anything. Then I realised the hedges were all connected. I walked the twine around the whole garden, the path I'd been standing on grew into hedge, and the hedges turned into the road straight to the exit."*

The closest relatives I know of are loop-drawing logic puzzles (Slitherlink), Qix-style area capture, and whole-screen light/dark inversion games. None of them has a walking avatar whose own path draws a local inversion, and that's what's new here.

---

## Rules (the complete set; nothing else exists)

1. Move up, down, left or right onto **lawn**, a **post** or the **exit**. Stone and hedge block you.
2. A **twine** runs from the last post you touched along every cell you've walked. You can't step on your own twine. Stepping back onto the cell you just came from reels one cell back in.
3. **Closing a loop:** step back onto the post your twine is tied to. Every cell *enclosed* by the loop turns over: hedge becomes lawn and lawn becomes hedge. Stone, posts and the exit never change, and cells under the twine never change. Then the twine resets.
4. Stepping onto a *different* post cuts the twine and ties it to that post.
5. Reach the exit to win.

Two properties you get for free:
- **No soft-locks.** Twine cells never flip, so the loop you just walked is always still walkable. Walking it again flips everything back, so every loop is its own undo. (The solver confirms 0% dead states on every level it could search exhaustively.) Keep a normal undo button anyway.
- **Implementing it is cheap.** On close, flood-fill from outside the map through every non-twine cell. Whatever the fill can't reach is inside.

## Legend (all grids)

| Glyph | Meaning | Suggested look |
|---|---|---|
| `#` | stone (never changes, blocks) | grey blocks |
| `%` | hedge (blocks; flips to lawn) | dark green bush |
| `-` | lawn (walkable; flips to hedge) | light grass |
| `o` | post (twine anchor; never flips) | wooden stake |
| `@` | player, starting on a post | |
| `X` | exit (never flips) | gate / glowing flower |

Coordinates are `(col,row)` with the origin at the top left. Moves are U/D/L/R; `R4` means four steps right. Each grid's raw rows are the lines after the `NN|` prefix.

---

## Level 1: "First Knot" (7×7)

```
   0123456
00|#######
01|#@----#
02|#-#%#-#
03|#-%X%-#
04|#-#%#-#
05|#-----#
06|#######
```
Player/post (1,1); exit (3,3); hedges (3,2) (2,3) (4,3) (3,4).

**Solution (20 moves):** `D4 R4 U4 L4` walks the ring back to the post and the four hedges sink. Then `D2 R2` to the exit.
**Teaches:** closing a loop at your post flips what's inside, and stone is immune (the corner stones stay put). The only space here is the ring, so even a player who is just exploring will close the loop. That's intended for an introduction that can't be failed.
**Verified by solver:** solvable, optimal 20; unsolvable with flipping switched off.

## Level 2: "Too Much Twine" (11×11)

```
   0         1
   01234567890
00|###########
01|#@--------#
02|#-#######-#
03|#-#-----#-#
04|#-#-#%#-#-#
05|#-#-%X%o--#
06|#-#-#%#-#-#
07|#-#-----#-#
08|#-#######-#
09|#---------#
10|###########
```
Player/post (1,1); second post (7,5); exit (5,5); pen hedges (5,4) (4,5) (6,5) (5,6).

**Solution (32 moves):** `R8 D4 L2` reaches the inner post, which re-ties the twine. `U2 L4 D4 R4 U2` circles the moat back to that post. `L2` to the exit.
**The tempting wrong move:** loop the big outer corridor, exactly as in Level 1. That flips the pen open, but it also turns the whole lawn moat into hedge, and the exit ends up sealed inside a new hedge ring. The failure is loud and readable. Walking the outer ring again undoes it.
**Teaches:** lawn inside a loop flips too, so keep loops tight. Posts re-tie your twine. This is also a deliberate *prime*: players learn here that "big loops bury things", and Level 5 turns that belief on its head.
**Verified by solver:** solvable, optimal 32; the outer-loop attempt leaves the exit unreachable until it is undone; unsolvable without flipping.

## Level 3: "Onion" (11×11)

```
   0         1
   01234567890
00|###########
01|#@--------#
02|#-%%%%%%%-#
03|#-%-----%-#
04|#-%-%%%-%-#
05|#-#o#X%-%-#
06|#-%-%%%-%-#
07|#-%-----%-#
08|#-%%%%%%%-#
09|#---------#
10|###########
```
Player/post (1,1); inner post (3,5), walled by stone at (2,5) and (4,5); exit (5,5). Layers from outside in: walkable ring → outer hedge ring → lawn ring (unreachable at first) → inner hedge ring → exit.

**Solution (86 moves, three loops):**
1. `D8 R8 U8 L8`: the outer loop. The outer hedge becomes lawn, but the lawn ring becomes hedge and the inner hedge becomes lawn, so the exit is still sealed, now one layer further in.
2. `R D R6 D6 L6 U2 L U5`: a second loop along the newly opened lane. The stone at (2,5) forces you to finish on the outer lane. This flips the middle ring back to lawn and the inner ring back to hedge.
3. `R D R D3` reaches the inner post. `D2 R4 U4 L4 D2` loops the middle ring and the inner hedge finally sinks. `U R2 D` to the exit.

**Teaches:** loops stack. A cell inside two loops flips twice and ends up back where it started, so you peel the onion one layer at a time.
**Verified by solver:** the intended solution is legal and wins; unsolvable without flipping. The full search hit its cap after the first flip opens wide lawn, so the optimum is *unknown*: no solution shorter than 59 moves exists, and none is shorter than 27 moves after the first loop. Three loops are needed by construction: at the start the only reachable cycle is the outer ring, and the inner post is sealed until the middle ring is lawn again.

## Level 4: "Keyhole" (10×9), a breather before the finale

```
   0123456789
00|##########
01|#@-#######
02|#--#######
03|#--#-----#
04|#--#-#%#-#
05|#--#-%X%-#
06|#----#%#-#
07|#--------#
08|##########
```
Player/post (1,1); exit (6,5); pen hedges (6,4) (5,5) (7,5) (6,6).

**Solution (43 moves):** `D6 R7 U4 L4 D3 L2 U5 L`. You go out down the left lane, round the pen, and back up the right lane to the post. The two lanes touch, so nothing but the pen is enclosed. Then `D5 R3 U R2` to the exit.
**Teaches:** you can't cross your twine, so a loop from a distant post needs a "keyhole": out along one lane, back along the lane right beside it. It's a short, satisfying technique level, and it comes after the hardest-so-far Level 3 so the set breathes before the finale. It also keeps a big-loop level out of the slot directly before Level 5, so the finale's idea isn't handed over the level before.
**Verified by solver:** solvable, optimal 43; 0 dead states; unsolvable without flipping.

## Level 5: "Inside Out" (12×12), the aha level

```
   0         1
   012345678901
00|############
01|#----------#
02|#-%%%%%%%%-#
03|#-%------%-#
04|#-%-%%%%-%-#
05|#@--%X#%%%-#
06|#-%-%##%-%-#
07|#-%-%%%%-%-#
08|#-%------%-#
09|#-%%%%%%%%-#
10|#----------#
11|############
```
Player/post (1,5); exit (5,5), shielded by stone at (6,5) (5,6) (6,6). The lawn path enters at (2,5) and runs round a C-shaped ring. A single hedge "bridge" at (8,5) is the only thing stopping that C from being a full ring around the inner hedge square.

**What the player sees and tries:** the obvious move is to step into the garden path. It wraps right around the exit, which is visible *one bush away* from (5,3) and (3,5). Everything learned so far says "loop around the hedges next to the exit", and the C-ring looks *one cell short* of allowing exactly that. That near miss is designed in. But the bridge at (8,5) can't be looped (there's no room), and nothing inside the garden can be looped either: before any flip, the **only cycle in the whole level is the outer corridor** (checked by script: one independent cycle).

**The insight:** the hedges are all one connected shape (outer hedge ring → bridge at (8,5) → inner square → exit), and that shape is the real path. Level 2 taught that a big loop turns your lawn into hedge. Here that's the point: loop the outer corridor, and the path you've been walking grows into hedge while the hedges become the road.

**Solution (56 moves):** `U4 R9 D9 L9 U5` circles the whole garden back to the post. Then `U3 R8 D3 L2 U L2 D`: across the old outer hedge, over the old bridge at (8,5), round the old inner hedge to the exit.

After the loop the garden reads like this (lawn and hedge swapped):
```
#@%%-X#----#   row 5: your old entry and path are now hedge; the bridge is open
```
**"Of course!" sentence:** "Of course: the hedges were connected the whole time. I didn't need to remove one bush, I needed to turn the whole garden over."
**Verified by solver:** solvable, optimal 56 (6 shortest sequences, all the same plan); unsolvable without flipping. The search capped *after* the flip, when the garden opens up, and found the optimum before the cap.

---

## How the set builds

| # | Name | New fact | Slot | Moves |
|---|---|---|---|---|
| 1 | First Knot | loops flip hedges; stone is immune | introduce | 20 |
| 2 | Too Much Twine | lawn flips too; posts re-tie (primes L5 as a *failure*) | gate | 32 |
| 3 | Onion | loops stack; double flip = undo | twist | 86 (≥59) |
| 4 | Keyhole | can't cross twine → out-and-back lanes | develop / breather | 43 |
| 5 | Inside Out | the big loop you were taught to fear is the answer; walls are the path | conclude | 56 |

**Ideas I considered and dropped:**
- Folding the map along a crease: Paper Trail already does it.
- A rotating room: there are too many rotate-the-world games.
- Your shadow as a second pawn under a fixed sun: a promising runner-up, but harder to read at a glance.

## Risks and what to watch in playtests

1. **Accidental solve in Level 5.** An explorer who walks the whole outer corridor will flip the garden without planning it. I kept it because they still get the reveal, and the L2 memory should make most players pause one step before closing. *Test:* do at least 5 of 8 players stop next to the post before closing the loop? If most close it blindly, make the last step deliberate, for example by having the post ask for a "tie" button press instead of tying automatically.
2. **Level 2's lesson has to stick.** *Watch:* can players say "lawn inside turns to hedge" after L2 without prompting? If not, the L5 twist has nothing to overturn.
3. **Level 3 might be a wall.** It is the longest level. If the median time is above roughly 2× Level 5, swap L3 and L4, or cut loop 2 by removing the stone at (2,5).
4. **Readability of "what's inside".** As the loop is about to close, preview the cells that will flip (a shimmer). This is the single most important piece of juice. Make the flip itself loud: sound plus a ripple outward from the post.
5. **Hint ladder for L5:** (1) "The exit is one bush away." (2) "Which hedges touch each other?" (3) "What did the big loop do in *Too Much Twine*?"

## Where the mechanic can go next (each a tested-rule idea, not yet built)

- A loop can be routed *over* a lawn cell to protect it, because cells under the twine never flip.
- A post sitting in the only corridor cuts any loop that tries to pass it.
- Chained loops, where one flip creates the ring the next loop needs.
- Later objects that care about hedge, such as sheep that only graze lawn, or water that flows along lawn. These give "make hedge on purpose" a use.

---

### Appendix: verification and the rules as code

I checked every grid with the level-design skill's checker scripts:
- **Format:** each grid passed a format check (fixed width, closed border, one start, one exit).
- **Solver:** each level was solved with a breadth-first solver using the exact rules above.
- **Needs the mechanic:** each was re-solved with flipping disabled, and all five became unsolvable.
- **Not modelled:** animation, camera, and how players perceive the rules.

The rules as a drop-in prototype (Python). `step()` is your whole game logic:

```python
DIRS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
# state = (rope, hedges): rope = tuple of cells from the anchor post to the player
def enclosed(rope, w, h, cells):
    ropeset, seen, stack = set(rope), {(-1, -1)}, [(-1, -1)]
    while stack:
        c, r = stack.pop()
        for dc, dr in DIRS.values():
            n = (c + dc, r + dr)
            if n not in seen and n not in ropeset and -1 <= n[0] <= w and -1 <= n[1] <= h:
                seen.add(n); stack.append(n)
    return {p for p in cells if p not in seen and p not in ropeset}

def step(rope, hedges, move, stone, posts, exit_, w, h, cells):
    pos = rope[-1]; d = DIRS[move]; nxt = (pos[0] + d[0], pos[1] + d[1])
    if nxt not in cells or nxt in stone or nxt in hedges: return None       # blocked
    if len(rope) >= 2 and nxt == rope[-2]: return rope[:-1], hedges          # reel in
    if nxt == rope[0] and len(rope) >= 4:                                    # close loop
        flip = {p for p in enclosed(rope, w, h, cells)
                if p not in stone and p not in posts and p != exit_}
        return (nxt,), frozenset(hedges ^ flip)
    if nxt in rope: return None                                              # tangle
    if nxt in posts: return (nxt,), hedges                                   # re-tie
    return rope + (nxt,), hedges
```
