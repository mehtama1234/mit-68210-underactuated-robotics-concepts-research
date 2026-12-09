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
