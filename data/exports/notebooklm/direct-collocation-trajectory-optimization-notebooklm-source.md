# mit-68210-underactuated-robotics-concepts-research — Why Optimizing States and Controls Together Beats Shooting Forward From Start to Finish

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

---

# Why Optimizing States and Controls Together Beats Shooting Forward From Start to Finish

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** aim, pin, path, local, wild

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why is aiming a long robot motion strictly from the starting point so fragile compared to pinning checkpoints along the whole path?

When you aim an unstable robot strictly from step zero, a tiny nudge at the start explodes into a wild miss ten seconds later. Instead, drop checkpoint pins along the whole path and ask each neighbor pair to obey local physics. Adjusting local pins together stays calm and finds smooth paths fast. If pins are spaced too far apart, the path can cheat physics between pins.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Direct collocation makes both the trajectory states x(t_k) and controls u(t_k) explicit decision variables linked by local spline physics constraints instead of integrating forward from t=0 in one long shooting chain.
2. **Why it helps:** Local constraints create sparse banded gradients and avoid exponential sensitivity where a tiny tweak at t=0 wildly explodes the endpoint at t=T.
3. **Why that matters:** Long-horizon forward shooting gets numerically ill-conditioned on unstable systems like balancing robots, causing optimizers to stall or diverge.
4. **Simple picture:** Drawing a smooth curve between two cities by pinning thumbtacks every mile and adjusting neighboring tacks locally, instead of aiming a cannon from mile zero and praying it lands 100 miles away.
5. **What would disprove it:** Use too few time knots on a fast-oscillating motion: the smooth cubic spline between knots violates real physics mid-segment even when all knot constraints read zero error.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Planning a cross-country road trip by picking major highway junctions first instead of choosing one fixed steering angle in your driveway.
- **Where the analogy breaks:** Road junctions are static map points, whereas collocation enforces continuous differential equations (velocities and accelerations) across every knot pair.
- **Boundary / counterexample:** Smooth collocation assumes continuous dynamics; sharp impacts require mode-sequence or contact-implicit extensions.
- **Transfer puzzle:** A spacecraft trajectory planner tries to optimize a 6-month slingshot around Mars by tweaking only initial thruster burns at launch, and the solver diverges wildly. *Why does transcribing intermediate positions and burns as joint variables fix convergence?*
  - *Strong answer:* Identifies exponential sensitivity of single-shooting on unstable or long horizons and explains how direct collocation uses sparse local physics constraints across knots.
  - *Common misconception:* Thinks direct collocation ignores real physics because it does not integrate sequentially from t=0 during every step.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Direct collocation** (Trajectory optimization that treats both states and controls at knot points as variables linked by local physics defects.), **Single shooting sensitivity** (Exponential amplification of early control changes over long unstable rollouts.)
- **Source:** `research/deep-surveys/direct-collocation-trajectory-optimization.md` (SHA-256: `e8ab738ce2dcd5be…`)
- **What proof does not establish:** Zero defect error at discrete collocation knots does not guarantee exact continuous-time physics if knots are too sparse.
