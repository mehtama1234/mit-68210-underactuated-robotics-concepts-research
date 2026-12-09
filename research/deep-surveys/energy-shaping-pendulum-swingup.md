# Deep Survey: Energy-Shaping Control for Pendulum Swing-Up

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `energy-shaping-pendulum-swingup`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/energy-shaping-pendulum-swingup.json`
- **Course Anchor:** Chapter 2 (*The Simple Pendulum*) and Chapter 3 (*Acrobots, Cart-Poles, and Quadrotors*) in `raw-material/sources/mit-underactuated-toc.html`

## 1. Core Mechanism
A torque-limited pendulum cannot be lifted statically to the upright position $\theta = \pi$ if its maximum motor torque $u_{\max}$ is smaller than the peak gravitational torque $m g l$. A naive controller that pushes continuously in one direction stalls partway up where gravity balances motor torque.

**Energy-shaping control** exploits the system's natural dynamics rather than fighting them. Total mechanical energy is $E(\theta, \dot{\theta}) = \frac{1}{2} m l^2 \dot{\theta}^2 - m g l \cos(\theta)$, with upright target energy $E_d = m g l$. By applying torque aligned with velocity:
$$u = -k_e \dot{\theta} (E - E_d)$$
(clipped to $[-u_{\max}, u_{\max}]$), the controller pumps positive work into the swing on every pass until $E \to E_d$. Once the pendulum coasts into the capture basin near $\theta = \pi$, a local linear stabilizer (such as LQR) catches and balances it upright.

## 2. Failure Mode and Boundary Condition
- **Strong vs. weak motor:** If $u_{\max} > m g l$, direct hoisting succeeds in one swing without pumping. Energy shaping is essential specifically when $u_{\max} < m g l$.
- **Friction damping:** Physical joint damping drains energy on each pass; if $u_{\max}$ is smaller than the friction loss per half-swing, energy cannot accumulate up to $E_d$.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/energy-shaping-pendulum-swingup.json`.
- Verified deterministically in `labs/lab01_energy_shaping_pendulum_swingup.py` by simulating a torque-limited pendulum ($u_{\max} = 0.35\,m g l$) under constant max torque (stalling below upright) vs. energy-shaping pump + local upright catch (reaching and holding $\theta = \pi$).
