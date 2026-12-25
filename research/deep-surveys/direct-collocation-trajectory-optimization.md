# Local Spline Constraints Prevent Numerical Blow-Up in Unstable Trajectories

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `direct-collocation-trajectory-optimization`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/direct-collocation-trajectory-optimization.json`
- **Course Anchor:** Chapter 10 (*Trajectory Optimization*) in `raw-material/sources/mit-underactuated-toc.html`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`

**Why does planning a full motion from start to finish in one forward pass cause tiny early errors to blow up the solver?**

## 1. Core Mechanism
In single shooting, only the motor command sequence $u(t)$ is chosen by the optimizer; the path $x(t)$ is computed by stepping forward in time from $t = 0$ to $t = T$. On unstable or long-horizon systems, a tiny change in $u(0)$ grows exponentially over time. That amplification ruins the end-state gradient and causes solvers to stall or diverge.

Direct collocation places both the states $x_k = x(t_k)$ and commands $u_k = u(t_k)$ at $N$ discrete knot points as explicit decision variables. Continuous physics $\dot{x} = f(x, u)$ is enforced only between neighboring knots $(k, k+1)$ through trapezoidal or Hermite-Simpson spline defect checks. Because each check links only adjacent knots, the derivative matrix stays sparse and banded, removing exponential forward-integration blow-up.

## 2. Failure Mode and Boundary Condition
- **Knot spacing:** When time knots are spaced too far apart relative to fast swings or sharp hits, the smooth curve between knots can break real physics mid-segment even when knot defects equal zero.
- **Smoothness assumption:** Standard direct collocation assumes smooth motion equations; sudden impacts require mode-sequence or contact-implicit setups.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/direct-collocation-trajectory-optimization.json`.
- Verified deterministically in `labs/lab03_direct_collocation_trajectory_optimization.py` by comparing endpoint sensitivity $\partial x(T)/\partial u(0)$ of forward shooting on an unstable mode ($\dot{x} = 1.5 x + u$, reaching $273.26\times$ at $6\text{ s}$) against direct collocation's bounded local coupling ($1.0375$, sensitivity explosion ratio $263.4$).
