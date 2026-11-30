# Why Grid-Based Exact Optimal Control Hits an Exponential Wall Past Four Dimensions

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit68210-curse-of-dimensionality`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/mit-underactuated-toc.html`
- **SHA-256:** `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Hamilton-Jacobi-Bellman (HJB) dynamic programming solves global optimal control exactly on a discretized state grid, revealing why high-dimensional robots must switch to local trajectory optimization or function approximation.
2. **Why it helps:** Understanding that a 50-point grid per axis grows as 50^d explains exactly why global tabular DP works miraculously for a 2D pendulum (2,500 cells) yet exceeds the atoms in the universe for a 12D drone.
3. **Why that matters (`boundary_constraint` limit):** State-space volume grows exponentially with degrees of freedom, imposing an absolute computational wall on global grid enumeration.
4. **Simple picture:** Checking 10 positions along a 1-meter string takes 10 checks; checking every 10 cm inside a 10-dimensional room takes ten billion checks.
5. **Disproof test:** If a 12-joint system decouples into six completely independent 2-joint subsystems, each 2D grid stays tiny and avoids the 12D product explosion.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `grid`, `axes`, `joint`, `wall`, `fast`
- **Question & purpose:** Why can we compute the exact globally best policy for a simple pendulum in two seconds, yet never do the same grid calculation for a walking humanoid?
- **Plain answer:** A simple pendulum only has two numbers to track—angle and speed—so a 50-by-50 grid has just 2,500 squares and solves fast. Every extra joint adds two new axes and multiplies the grid size by 2,500 again. By six joints, the grid hits an impossible wall larger than all memory on Earth, forcing local or approximate methods.
- **Answer-changing condition:** If a big robot splits into completely separate independent limbs that never affect each other, small grids still work for each limb alone.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Guessing a 2-digit bike lock (100 tries) versus guessing a 12-digit vault code (one trillion tries).
- **What the analogy does NOT preserve:** Physical robot dynamics are smooth and structured, which is why local trajectory optimization, LQR, and neural value approximations can still succeed where blind grids fail.
- **Unfamiliar transfer puzzle:** An engineer uses exact grid value iteration on a 2-state battery controller and tries to extend the same grid code to a 10-state microgrid. Why does RAM overflow instantly?
- **Same mechanism:** Exponential growth k^d in grid cells makes tabular dynamic programming intractable beyond ~4–5 continuous dimensions.

### Transfer Rubric

- **Strong:** Computes k^d exponential grid growth and recommends switching to MPC, trajectory optimization, LQR, or approximate RL for the 10-state microgrid.
- **Partial:** Says 10 states is too many for a grid without quantifying exponential growth or naming scalable alternatives.
- **Misconception:** Thinks a faster GPU cluster can run exact dense 10D grid value iteration.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Curse of dimensionality** | Exponential k^d growth in grid cells as continuous state dimensions d increase. |
| **Hamilton-Jacobi-Bellman (HJB) equation** | The continuous-time global optimality condition solvable by grids in low dimensions and approximated in high dimensions. |

### Evidence Boundaries

- **Boundaries:** Covers grid-based HJB scaling from MIT 6.8210.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/mit-underactuated-toc.html: Dynamic Programming and Curse of Dimensionality
