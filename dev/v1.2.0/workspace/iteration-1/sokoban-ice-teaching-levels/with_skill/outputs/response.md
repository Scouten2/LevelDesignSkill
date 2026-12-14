Here are three levels that teach ice one idea at a time. By Level 3 the player should be thinking: "ice doesn't stop anything, so I have to build my own stops."

- **Level 1, Glide:** you and boxes slide, and you stop when you come off the ice.
- **Level 2, Backstop:** walls, pillars and boxes stop things on ice. Plan every stop, for the box and for yourself.
- **Level 3, Brake:** there is no pillar where you need one, so push one box onto the ice to act as the wall that stops the other.

Each level below is the raw text to paste: no trailing spaces, every row the same width. I checked all three with a Sokoban+ice solver. Each intended solution works and is the shortest possible, and none of the levels can be solved the normal Sokoban way.

---

## Level 1: Glide (9×5)

```
#########
#@-~~~~-#
#######-#
#.~~~$--#
#########
```

**Solution:** `RRDDLL` (6 moves)

- The second `R` steps onto the ice and slides you all the way to the far side. You learn to slide yourself before any box is involved.
- The last `L` pushes the box once, and it slides across the whole lane onto the goal.
- You can't fail this level: there is only one push and it is the right one. The two things to notice are "I slid" and "one push sent the box all the way".

Solver check: shortest solution is 6 moves with 1 push, and there is only one solution. With the ice turned into plain floor it takes 4 pushes, so the ice is doing the work.

## Level 2: Backstop (10×6)

```
##########
###~~~~~.#
#@$~~~~#-#
#--~~~~~-#
#--------#
##########
```

**Solution:** `RRDRUUDLUR` (10 moves)

1. `R`: the box slides right and stops against the pillar.
2. `R`: you slide too, and stop against the box. This is the first time a box acts as your brake, which sets up Level 3.
3. `D R`: slide down off the ice onto the bottom shore, then step right.
4. `U U`: slide up, stop under the box, then push it. It stops against the top wall, which puts it in the goal's row.
5. `D L U`: back to the shore, then slide up column 5. The top wall stops you exactly where you need to stand.
6. `R`: the box slides into the goal.

- **The mistake players will try:** walking right along row 3 to get under the box. That slides them off the far end of the ice. It costs nothing, since they just walk back, and it teaches "you can't stop on ice unless something stops you."
- Almost nothing in this level leads to a dead end (1.6% of reachable states), so struggling players can experiment freely.

Solver check: shortest solution is 10 moves with 3 pushes, and there is only one solution. Without ice the shortest solution is 7 pushes along a different route, and the normal Sokoban solution is illegal on the real level.

## Level 3: Brake (10×7)

```
##########
#####.-###
###~~~$###
###~~~~###
#@$~~~~~.#
#-----####
##########
```

**Solution:** `DRRURURDLDLLURRDRULDLURR` (24 moves)

1. `D R R U R U R`: walk round to the nook above the top box (A). On the way you slide up column 3 and stop against the top wall, then slide right and stop against A.
2. `D`: push A down. It slides to the bottom of the pond and becomes a brake. This is the key move.
3. `L D L L U`: slide back round to the start.
4. `R`: push the lower box (B). It slides along the bottom lane and **stops against A**, directly below the top goal.
5. `R D R U`: get under B and push it up into the top goal. You slide up behind it.
6. `L D L U R`: slide back round, then slide right along the bottom lane and stop against A.
7. `R`: push A into the right-hand goal.

- **The trap, which is intended:** the obvious first move is to push B right. It slides straight onto the right-hand goal, which feels like progress. But then A has no way to reach the top goal, so the level is lost. The player has to undo and work out that A must go down first. This is the only dead-end first push. Make sure undo or restart is one key press.
- **Signature moment:** a box that was a goal a moment ago is now the wall that stops the next box. Then it becomes cargo again.

Solver check: shortest solution is 24 moves with 4 pushes. It is the hardest of the three by the usual Sokoban difficulty measures: the boxes have to be moved in an interleaved order (A, then B, then A), and 1 of the 2 possible first pushes is a trap. There are 2 shortest solutions, but both push the boxes in the same order and differ only in how you walk. Without ice the shortest solution is 10 pushes along a completely different route.

---

## Ice rules these solutions assume (please check them against your Godot code)

The solutions are exact only if your game does the following. The first three match the rule you described.

1. **A slide stops** when the next tile is a wall or a box, or when the mover steps onto a non-ice tile. It stops *on* that tile. Goals and floor are not ice, so a box sliding over a goal stops on it.
2. **Pushing a box onto ice:** the box slides away, and you step into the tile it left. If that tile is ice, you slide too, until you stop right behind the box.
3. **A sliding player doesn't push boxes.** You stop next to the box, and a sliding box stops against another box.
4. **One key press is one move,** however far you slide.

If your game handles rule 2 differently and keeps the player on the tile after a push, only Level 3 changes. After the 18th move (`U`) you would already be standing next to A, so the ending becomes just `R`. The full solution would then be `DRRURURDLDLLURRDRUR` (19 moves). I didn't run that variant through the solver; I traced it by hand.

## Worth watching when you playtest

- **Level 1:** right after the first slide, ask the player what ice does. If they can't say it, add an ice-specific sound or a short skid trail.
- **Level 2:** check whether players slide off the end of row 3 at least once, and how quickly they think of the bottom shore. If most of them get stuck for more than a minute, make the pillar look more distinct from an ordinary wall.
- **Level 3:** the right reaction to the trap is "oh, I need a stopper." If players instead blame the game, make A's nook and the bottom wall under column 6 easier to read, but keep the trap.
- Coordinates are (column, row) with (0,0) at the top left. The key pieces are the pillar at (7,2) in Level 2 and box A at (6,2) in Level 3. These are the tiles to keep readable once you add art.
