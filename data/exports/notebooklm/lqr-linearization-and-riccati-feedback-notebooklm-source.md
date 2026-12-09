# mit-68210-underactuated-robotics-concepts-research — Why Local Linearization Turns Nonlinear Balancing Into One Optimal Feedback Gain

# Deep Survey: LQR Linearization and Riccati Feedback

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `lqr-linearization-and-riccati-feedback`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/lqr-linearization-and-riccati-feedback.json`
- **Course Anchor:** Chapter 8 (*Linear Quadratic Regulators*) in `raw-material/sources/mit-underactuated-robotics-concepts-research` (`raw-material/sources/mit-underactuated-toc.html`)

## 1. Core Mechanism
High-dimensional underactuated robots (such as cart-poles, quadrotors, and humanoids) have strongly coupled nonlinear dynamics where tuning independent single-joint PID loops often causes one axis to destabilize another.

The **Linear Quadratic Regulator (LQR)** takes a nonlinear system $\dot{x} = f(x, u)$ around an equilibrium $(x^*, u^*)$, computes the local linear tangent model $\dot{\bar{x}} = A\bar{x} + B\bar{u}$, and defines a quadratic cost $\int_0^\infty (\bar{x}^T Q \bar{x} + \bar{u}^T R \bar{u})\,dt$ trading state error against actuator effort. Solving the **Continuous Algebraic Riccati Equation (CARE)**:
$$A^T S + S A - S B R^{-1} B^T S + Q = 0$$
yields both the exact optimal linear feedback gain $K = R^{-1} B^T S$ (handling all coupled joints simultaneously) and a local quadratic Lyapunov cost-to-go $V(\bar{x}) = \bar{x}^T S \bar{x}$.

## 2. Failure Mode and Boundary Condition
- **Small-angle validity:** Because $A$ and $B$ come from a first-order Taylor expansion around $(x^*, u^*)$, LQR only holds while the state remains close to the linearization point. Large angular deviations (e.g., 60 degrees from upright) break the linear approximation and cause LQR to fail unless paired with nonlinear trajectory planning or MPC.
- **Actuator saturation:** Pure infinite-horizon LQR assumes unconstrained $u = -K\bar{x}$; hard torque limits shrink the true stabilizing region.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/lqr-linearization-and-riccati-feedback.json`.
- Verified deterministically in `labs/lab02_lqr_linearization_and_riccati_feedback.py` by solving the Riccati equation for a linearized inverted pendulum and verifying stabilization from a small tilt (10 degrees) vs. divergence from a large tilt (70 degrees).

---

# Why Local Linearization Turns Nonlinear Balancing Into One Optimal Feedback Gain

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** tilt, small, cost, effort, balance

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a robot balance a ten-joint upright body automatically without an engineer hand-tuning dozens of fighting knobs?

For any small tilt near upright, curved robot physics acts almost like a clean straight-line rule. Writing a simple cost that weighs tilt error against motor effort lets one exact equation compute the best coupled balance rule for every joint at once. Once a tilt grows large, the straight-line rule stops matching real physics and nonlinear planning must take over.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Linear Quadratic Regulator (LQR) linearizes nonlinear robot dynamics around an upright point and solves the Riccati equation for the exact optimal linear feedback gain K.
2. **Why it helps:** Solving one matrix equation automatically balances state error against motor effort across all coupled joints simultaneously—even in high dimensions where hand-tuning PID gains fails.
3. **Why that matters:** High-dimensional coupled systems like humanoids or quadrotors have cross-coupled dynamics where tuning one joint's gain destabilizes another.
4. **Simple picture:** Balancing a broomstick on your palm by moving your hand in exact proportion to both tilt angle and tilt speed, calculated once from the broom's length and weight.
5. **What would disprove it:** Tilt the inverted pendulum 70 degrees away from upright: the linear tangent approximation breaks down and pure linear LQR fails to catch it.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Zooming in on a tiny piece of a curved road until it looks straight so simple steering corrections hold the lane cleanly.
- **Where the analogy breaks:** Driving a straight lane has one steering wheel, whereas LQR automatically computes coupled cross-terms across every joint and velocity simultaneously.
- **Boundary / counterexample:** Pure infinite-horizon LQR ignores hard actuator torque limits and breaks down once large angles leave the linear tangent region.
- **Transfer puzzle:** A reusable rocket balances vertically during landing with coupled pitch, lateral drift, and gimbal angle. *Why does one LQR matrix outperform three separate hand-tuned single-axis controllers?*
  - *Strong answer:* Explains local linearization around hover plus Riccati optimal gain handling coupled states and actuator effort tradeoffs, noting large-angle limits.
  - *Common misconception:* Thinks LQR works globally for arbitrarily large flips and 180-degree swings.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Linear Quadratic Regulator (LQR)** (The exact optimal linear feedback law minimizing quadratic state error plus control effort on linearized dynamics.), **Algebraic Riccati Equation** (The matrix equation whose solution gives both the optimal feedback gain and a local cost-to-go bowl.)
- **Source:** `research/deep-surveys/lqr-linearization-and-riccati-feedback.md` (SHA-256: `92d01e0a60ec7ee4…`)
- **What proof does not establish:** Local LQR optimality does not guarantee global stabilization when angles grow large or motors saturate.
