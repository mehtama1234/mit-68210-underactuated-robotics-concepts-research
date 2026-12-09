# Why Grid-Based Exact Optimal Control Hits an Exponential Wall Past Four Dimensions

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** grid, axes, joint, wall, fast

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can we compute the exact globally best policy for a simple pendulum in two seconds, yet never do the same grid calculation for a walking humanoid?

A simple pendulum only tracks two numbers, angle and speed, so a 50-by-50 grid has just 2,500 squares and solves fast. Every extra joint adds two new axes and multiplies the grid size by 2,500 again. By six joints, the grid hits an impossible wall larger than computer memory. If limbs never interact, small separate grids still work.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Hamilton-Jacobi-Bellman (HJB) dynamic programming solves global optimal control exactly on a discretized state grid, revealing why high-dimensional robots must switch to local trajectory optimization or function approximation.
2. **Why it helps:** Counting that a k-point grid per axis grows as k^d explains why global tabular DP solves a 2D pendulum in milliseconds yet exceeds memory limits past four dimensions.
3. **Why that matters:** State-space volume grows exponentially with degrees of freedom, imposing an absolute computational wall on global grid enumeration.
4. **Simple picture:** Checking 10 positions along a 1-meter string takes 10 checks; checking every 10 cm inside a 10-dimensional room takes ten billion checks.
5. **What would disprove it:** If a 12-joint system decouples into six completely independent 2-joint subsystems, each 2D grid stays tiny and avoids the 12D product explosion.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Guessing a 2-digit bike lock (100 tries) versus guessing a 12-digit vault code (one trillion tries).
- **Where the analogy breaks:** Physical robot dynamics are smooth and structured, which is why local trajectory optimization, LQR, and neural value approximations can still succeed where blind grids fail.
- **Boundary / counterexample:** At k = 50 points per axis and a 1 GB memory budget, dense grids fit up to d = 4 dimensions and overflow at d = 5 unless subsystems decouple.
- **Transfer puzzle:** An engineer uses exact grid value iteration on a 2-state battery controller and tries to extend the same grid code to a 10-state microgrid. *Why does RAM overflow instantly, and what control alternatives scale to 10 states?*
  - *Strong answer:* Computes k^d exponential grid growth and recommends switching to MPC, trajectory optimization, LQR, or approximate RL for the 10-state microgrid.
  - *Common misconception:* Thinks a faster GPU cluster can run exact dense 10D grid value iteration.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Curse of dimensionality** (Exponential k^d growth in grid cells as continuous state dimensions d increase.), **Hamilton-Jacobi-Bellman (HJB) equation** (The continuous-time global optimality condition solvable by grids in low dimensions and approximated in high dimensions.)
- **Source:** `research/deep-surveys/curse-of-dimensionality-dynamic-programming.md` (SHA-256: `ebe1c42eb6331323…`)
- **What proof does not establish:** Tabular grid intractability does not rule out polynomial-time local or approximate optimal control on smooth dynamical systems.
