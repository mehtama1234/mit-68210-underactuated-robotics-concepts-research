# Dense Control Grids Fail Exponentially When Joint Count Grows

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `curse-of-dimensionality-dynamic-programming`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/curse-of-dimensionality-dynamic-programming.json`
- **Course Anchor:** Chapter 7 (*Dynamic Programming*: Continuous dynamic programming, Linear Programming Dynamic Programming, Sums-of-Squares Dynamic Programming) in `raw-material/sources/mit-underactuated-toc.html`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`

**Why does adding a single robot joint turn a control grid that fits in small memory into an impossible storage problem?**

## 1. Core Mechanism
Dynamic programming and its continuous-time counterpart, the Hamilton-Jacobi-Bellman (HJB) equation, compute the globally best feedback rule by solving Bellman's principle of optimality over a divided grid of the robot's state space. For a 2-state system such as a simple pendulum $(\theta, \dot{\theta})$, a $50 \times 50$ grid contains only $2{,}500$ cells and settles in seconds to a globally best swing-up and balance rule.

Every added joint brings two continuous state numbers: position and speed. When a grid uses $k$ points per axis across $d$ state dimensions, the total cell count grows as $k^d$. This exponential growth—the curse of dimensionality—forces multi-joint robots to leave dense global grids behind and use local path optimization, linear feedback, or smooth function approximations such as Sums-of-Squares or neural value functions.

## 2. Failure Mode and Boundary Condition
With $k = 50$ grid points per axis and a fixed $1\text{ GB}$ memory cap ($\approx 1.25 \times 10^8$ `float64` numbers), a dense grid fits comfortably at $d = 2$ ($2{,}500$ cells) and $d = 4$ ($6.25 \times 10^6$ cells, $\approx 50\text{ MB}$). At $d = 5$, it crosses the $1\text{ GB}$ wall ($3.125 \times 10^8$ cells, $\approx 2.5\text{ GB}$), and at $d = 12$ (a 6-joint arm or quadrotor) it reaches $2.44 \times 10^{20}$ cells. Within grid-based dynamic programming, the only structural escape from this wall is subsystem decoupling: if a $d$-dimensional system splits into $d/2$ independent 2D parts, storage grows linearly as $(d/2)k^2$ rather than $k^d$ (staying under $20{,}000$ cells up to $d = 12$).

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/curse-of-dimensionality-dynamic-programming.json`.
- Covers grid-based HJB scaling from MIT 6.8210 Chapter 7; approximate dynamic programming, Sums-of-Squares, and path optimization trade global guarantees for polynomial or linear scaling in $d$.
- Verified deterministically in `labs/lab05_curse_of_dimensionality_dynamic_programming.py` by running exact 2D Value Iteration (origin cost $0.0$, offset cost $4.4945$) and sweeping state dimension $d \in [2, 12]$ at $k = 50$ to pinpoint the $d = 5$ memory-wall crossover.
