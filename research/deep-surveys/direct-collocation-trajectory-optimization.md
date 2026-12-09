# Deep Survey: Direct Collocation for Trajectory Optimization

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `direct-collocation-trajectory-optimization`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/direct-collocation-trajectory-optimization.json`
- **Course Anchor:** Chapter 10 (*Trajectory Optimization*) in `raw-material/sources/mit-underactuated-toc.html`

## 1. Core Mechanism
In **single shooting**, only the control sequence $u(t)$ is an optimization variable; the trajectory $x(t)$ is computed by integrating forward from $t=0$ to $t=T$. On unstable or long-horizon systems, a tiny perturbation in $u(0)$ grows exponentially over time, making the terminal state gradient ill-conditioned and causing optimizers to stall or diverge.

**Direct collocation** transcribes both states $x_k = x(t_k)$ and controls $u_k = u(t_k)$ at $N$ discrete knot points as explicit decision variables. Continuous physics $\dot{x} = f(x, u)$ is enforced locally between adjacent knots $(k, k+1)$ via trapezoidal or Hermite-Simpson spline defect constraints. Because each constraint only couples neighboring knots, the Jacobian matrix is **sparse and banded**, eliminating exponential forward-integration sensitivity.

## 2. Failure Mode and Boundary Condition
- **Knot spacing:** If time knots are too sparse relative to fast oscillations or sharp impacts, the smooth polynomial spline between knots can violate real physics mid-segment even when knot defects are zero.
- **Smoothness assumption:** Standard direct collocation assumes smooth dynamics; hybrid impacts require mode-sequence or contact-implicit formulations.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/direct-collocation-trajectory-optimization.json`.
- Verified deterministically in `labs/lab03_direct_collocation_trajectory_optimization.py` by comparing the sensitivity (endpoint amplification $\partial x(T)/\partial u(0)$) of forward shooting on an unstable mode ($\dot{x} = \lambda x + u$, $\lambda > 0$) against the bounded local condition number of collocation defect constraints.
