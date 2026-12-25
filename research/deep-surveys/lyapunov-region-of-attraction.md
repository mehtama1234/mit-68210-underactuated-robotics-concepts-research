# Energy-Drop Bowls Certify Safe Recovery Across Continuous States

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `lyapunov-region-of-attraction`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/lyapunov-region-of-attraction.json`
- **Course Anchor:** Chapter 9 (*Lyapunov Analysis*) in `raw-material/sources/mit-underactuated-toc.html`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`

**Why can thousands of random simulation runs miss a failure state that a single decreasing scalar function rules out completely?**

## 1. Core Mechanism
Testing thousands of random starting states can still miss a narrow unstable pocket in a continuous state space. Lyapunov analysis certifies an entire continuous set of starting states at once without simulating every individual path.

Given a balance point at $x = 0$, we choose a positive scalar function $V(x)$ ($V(0) = 0$, $V(x) > 0$ for $x \neq 0$) whose time rate of change along system motion is strictly negative inside a level set $\Omega_\rho = \{x : V(x) \le \rho\}$:
$$\dot{V}(x) = \nabla V(x) \cdot f(x) < 0 \quad \forall x \in \Omega_\rho \setminus \{0\}$$
Because $V(x)$ drops strictly everywhere inside $\Omega_\rho$, no path starting inside that level set can ever cross its boundary $\partial \Omega_\rho$. This certifies $\Omega_\rho$ as a guaranteed inner bound on the Region of Attraction (ROA).

## 2. Failure Mode and Boundary Condition
- **Boundary and torque limits:** Outside the certified level set $\Omega_\rho$, nonlinearities or motor torque caps can flip the sign of $\dot{V}(x)$, letting paths escape.
- **Model mismatch:** A Lyapunov proof holds for the mathematical model $f(x)$; unmodeled friction, delay, or mass errors can shrink the real physical ROA.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/lyapunov-region-of-attraction.json`.
- Verified deterministically in `labs/lab04_lyapunov_region_of_attraction.py` by computing the quadratic Lyapunov function $V(x) = x^T S x$ for a closed-loop nonlinear pendulum, certifying $\rho = 0.52$, and confirming convergence inside ($V = 0.36$) versus escape outside ($V = 4.84$).
