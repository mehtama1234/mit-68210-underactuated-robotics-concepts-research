# Deep Survey: Lyapunov Analysis and Region of Attraction (ROA)

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `lyapunov-region-of-attraction`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/lyapunov-region-of-attraction.json`
- **Course Anchor:** Chapter 9 (*Lyapunov Analysis*) in `raw-material/sources/mit-underactuated-toc.html`

## 1. Core Mechanism
Testing thousands of Monte Carlo initial conditions can still miss a narrow unstable corner in a continuous state space. **Lyapunov analysis** certifies an entire continuous set of initial states at once without simulating every trajectory.

Given an equilibrium at $x = 0$, we seek a positive-definite scalar "energy bowl" function $V(x)$ ($V(0) = 0$, $V(x) > 0$ for $x \neq 0$) whose time derivative along system trajectories is strictly negative inside a level set $\Omega_\rho = \{x : V(x) \le \rho\}$:
$$\dot{V}(x) = \nabla V(x) \cdot f(x) < 0 \quad \forall x \in \Omega_\rho \setminus \{0\}$$
Because $V(x)$ strictly decreases everywhere inside $\Omega_\rho$, no trajectory starting inside the bowl can ever cross its rim $\partial \Omega_\rho$, certifying $\Omega_\rho$ as an inner bound on the **Region of Attraction (ROA)**.

## 2. Failure Mode and Boundary Condition
- **Rim / saturation limit:** Outside the certified level set $\Omega_\rho$, nonlinearities or actuator saturation can reverse the sign of $\dot{V}(x)$, allowing trajectories to escape.
- **Model mismatch:** A Lyapunov certificate proves stability for the mathematical model $f(x)$; unmodeled hardware friction, delay, or mass errors can shrink the true physical ROA.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/lyapunov-region-of-attraction.json`.
- Verified deterministically in `labs/lab04_lyapunov_region_of_attraction.py` by computing the quadratic Lyapunov function $V(x) = x^T S x$ for a closed-loop nonlinear pendulum, finding the largest certified level-set $\rho$ where $\dot{V}(x) < 0$ everywhere on the rim, and verifying that trajectories inside $\Omega_\rho$ converge while states beyond the rim can escape.
