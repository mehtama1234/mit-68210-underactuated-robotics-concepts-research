# Linear Feedback Balances Coupled Joints Only Near the Target Angle

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `lqr-linearization-and-riccati-feedback`
- **Primary Source:** `raw-material/sources/mit-underactuated-robotics-concepts-research` -> `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/lqr-linearization-and-riccati-feedback.json`
- **Course Anchor:** Chapter 8 (*Linear Quadratic Regulators*) in `raw-material/sources/mit-underactuated-toc.html`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`

**Why does a single linear feedback rule balance many coupled joints smoothly near upright yet fail completely after a large tilt?**

## 1. Core Mechanism
Multi-joint underactuated robots—such as cart-poles, quadrotors, and walking machines—have strongly coupled nonlinear physics where tuning separate single-joint loops often causes one joint to destabilize another.

The Linear Quadratic Regulator (LQR) takes a nonlinear system $\dot{x} = f(x, u)$ around a target balance point $(x^*, u^*)$, builds a local straight-line model $\dot{\bar{x}} = A\bar{x} + B\bar{u}$, and sets a quadratic cost $\int_0^\infty (\bar{x}^T Q \bar{x} + \bar{u}^T R \bar{u})\,dt$ trading state error against motor effort. Solving the Continuous Algebraic Riccati Equation:
$$A^T S + S A - S B R^{-1} B^T S + Q = 0$$
gives both the exact optimal linear feedback gain $K = R^{-1} B^T S$ (coordinating all coupled joints together) and a local quadratic cost-to-go $V(\bar{x}) = \bar{x}^T S \bar{x}$.

## 2. Failure Mode and Boundary Condition
- **Small-angle validity:** Because $A$ and $B$ come from a first-order straight-line approximation around $(x^*, u^*)$, LQR holds only while the state stays close to that point. Large tilts break the linear approximation and cause LQR to fail unless paired with nonlinear path planning or receding-horizon control.
- **Actuator limits:** Infinite-horizon LQR assumes unconstrained commands $u = -K\bar{x}$; hard torque caps shrink the true safe recovery zone.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/lqr-linearization-and-riccati-feedback.json`.
- Verified deterministically in `labs/lab02_lqr_linearization_and_riccati_feedback.py` by solving the Riccati equation for a linearized inverted pendulum ($K = [4.317, 3.104]$), stabilizing a $10^\circ$ tilt to $0.0001^\circ$ final error while failing on a $70^\circ$ tilt ($99.24^\circ$ final error).
