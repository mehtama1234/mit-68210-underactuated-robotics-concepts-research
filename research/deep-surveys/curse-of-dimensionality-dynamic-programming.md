# Deep Survey: Curse of Dimensionality in Dynamic Programming

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `curse-of-dimensionality-dynamic-programming`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/curse-of-dimensionality-dynamic-programming.json`
- **Course Anchor:** Chapter 7 (*Dynamic Programming*: Continuous dynamic programming, Linear Programming Dynamic Programming, Sums-of-Squares Dynamic Programming) in `raw-material/sources/mit-underactuated-toc.html`

## 1. Core Mechanism
**Dynamic Programming (DP)** and its continuous-time counterpart, the **Hamilton-Jacobi-Bellman (HJB) equation**, compute the globally optimal feedback policy by solving Bellman's principle of optimality over a discretized grid of the robot's state space. For a 2-state system such as a simple pendulum $(\theta, \dot{\theta})$, a $50 \times 50$ grid contains only $2{,}500$ cells and converges in seconds to a globally optimal swing-up and stabilization policy.

However, each additional joint adds two continuous state dimensions (position and velocity). If a grid uses $k$ discretization points per axis across $d$ state dimensions, the total number of cells scales exponentially as $k^d$. This exponential explosion—the **curse of dimensionality**—forces high-dimensional robots to abandon dense global grids in favor of local trajectory optimization, LQR, or smooth function approximation (e.g., Sums-of-Squares or neural value functions).

## 2. Failure Mode and Boundary Condition
With $k = 50$ grid points per axis and a fixed memory budget (e.g., $1\text{ GB} \approx 1.25 \times 10^8$ `float64` values), a dense grid remains tractable at $d = 2$ ($2{,}500$ cells) and $d = 4$ ($6.25 \times 10^6$ cells, $\approx 50\text{ MB}$), but crosses the memory wall at $d = 5$ ($3.125 \times 10^8$ cells, $\approx 2.5\text{ GB}$) and reaches $2.44 \times 10^{20}$ cells at $d = 12$ (a 6-DOF robot or quadrotor). The only structural escape from this wall within tabular DP is **subsystem decoupling**: if a $d$-dimensional system decomposes into $d/2$ independent 2D subsystems, storage scales linearly as $(d/2)k^2$ instead of $k^d$.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/curse-of-dimensionality-dynamic-programming.json`.
- Covers grid-based HJB scaling from MIT 6.8210 Chapter 7; approximate DP, SOS, and trajectory optimization trade global optimality guarantees for polynomial/linear scaling in $d$.
- Verified deterministically in `labs/lab05_curse_of_dimensionality_dynamic_programming.py` by running exact 2D Value Iteration and sweeping state dimension $d \in [2, 12]$ and grid resolution $k$ to pinpoint the exact memory-wall crossover.
