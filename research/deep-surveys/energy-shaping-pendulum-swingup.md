# Torque-Limited Swings Reach Upright Only by Pumping Natural Energy

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `energy-shaping-pendulum-swingup`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/energy-shaping-pendulum-swingup.json`
- **Course Anchor:** Chapter 2 (*The Simple Pendulum*) and Chapter 3 (*Acrobots, Cart-Poles, and Quadrotors*) in `raw-material/sources/mit-underactuated-robotics-concepts-research` (`raw-material/sources/mit-underactuated-toc.html`)
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`

**Why can a weak motor that cannot hold a pendulum sideways still lift it all the way to the top?**

## 1. Core Mechanism
A torque-limited pendulum cannot be hoisted straight to the upright angle $\theta = \pi$ when its peak motor torque $u_{\max}$ is smaller than the peak gravity torque $m g l$. A steady push in one direction stalls partway up where gravity balances the motor.

Energy-shaping control works with the pendulum's natural swing instead of fighting it. Total mechanical energy is $E(\theta, \dot{\theta}) = \frac{1}{2} m l^2 \dot{\theta}^2 - m g l \cos(\theta)$, with upright target energy $E_d = m g l$. By applying torque aligned with velocity:
$$u = -k_e \dot{\theta} (E - E_d)$$
(clipped to $[-u_{\max}, u_{\max}]$), the controller adds positive work on each swing until $E \to E_d$. Once the pendulum coasts into the capture zone near $\theta = \pi$, a local linear balancer catches and holds it upright.

## 2. Failure Mode and Boundary Condition
- **Strong vs. weak motor:** When $u_{\max} > m g l$, direct lifting succeeds in a single rise without pumping. Energy shaping is required specifically when $u_{\max} < m g l$.
- **Friction damping:** Joint friction drains energy on every pass; if $u_{\max}$ is too small to replace the friction lost per half-swing, energy cannot build up to $E_d$.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/energy-shaping-pendulum-swingup.json`.
- Verified deterministically in `labs/lab01_energy_shaping_pendulum_swingup.py` by simulating a torque-limited pendulum ($u_{\max} = 0.35\,m g l$): constant max torque stalls at $38.22^\circ$ ($172.89^\circ$ final error), while energy-shaping pumping plus upright catch reaches $180.0^\circ$ with $0.0^\circ$ final error.
