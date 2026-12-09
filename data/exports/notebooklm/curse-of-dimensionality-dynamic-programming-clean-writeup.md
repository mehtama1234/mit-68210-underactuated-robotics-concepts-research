# Why Grid-Based Exact Optimal Control Hits an Exponential Wall Past Four Dimensions — Clean Companion Writeup

> **Domain:** `mit-68210-underactuated-robotics-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can we compute the exact globally best policy for a simple pendulum in two seconds, yet never do the same grid calculation for a walking humanoid?

A simple pendulum only tracks two numbers, angle and speed, so a 50-by-50 grid has just 2,500 squares and solves fast. Every extra joint adds two new axes and multiplies the grid size by 2,500 again. By six joints, the grid hits an impossible wall larger than computer memory. If limbs never interact, small separate grids still work.

## 2. 5-Rung Why-Ladder
1. **What changed:** Hamilton-Jacobi-Bellman (HJB) dynamic programming solves global optimal control exactly on a discretized state grid, revealing why high-dimensional robots must switch to local trajectory optimization or function approximation.
2. **Why it helps:** Counting that a k-point grid per axis grows as k^d explains why global tabular DP solves a 2D pendulum in milliseconds yet exceeds memory limits past four dimensions.
3. **Why that matters:** State-space volume grows exponentially with degrees of freedom, imposing an absolute computational wall on global grid enumeration.
4. **Simple picture:** Checking 10 positions along a 1-meter string takes 10 checks; checking every 10 cm inside a 10-dimensional room takes ten billion checks.
5. **What would disprove it:** If a 12-joint system decouples into six completely independent 2-joint subsystems, each 2D grid stays tiny and avoids the 12D product explosion.

## 3. Analogy & Where It Breaks
- **Familiar example:** Guessing a 2-digit bike lock (100 tries) versus guessing a 12-digit vault code (one trillion tries).
- **Where it breaks:** Physical robot dynamics are smooth and structured, which is why local trajectory optimization, LQR, and neural value approximations can still succeed where blind grids fail.

## 4. Active-Recall Transfer Check
- **Scenario:** An engineer uses exact grid value iteration on a 2-state battery controller and tries to extend the same grid code to a 10-state microgrid.
- **Question:** *Why does RAM overflow instantly, and what control alternatives scale to 10 states?*
- **Strong answer:** Computes k^d exponential grid growth and recommends switching to MPC, trajectory optimization, LQR, or approximate RL for the 10-state microgrid.
- **Common misconception:** Thinks a faster GPU cluster can run exact dense 10D grid value iteration.
