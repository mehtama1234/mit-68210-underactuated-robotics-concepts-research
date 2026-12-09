# Deep Survey: Passive Dynamic Walking and Limit Cycles

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `passive-dynamic-walking-limit-cycles`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/passive-dynamic-walking-limit-cycles.json`
- **Course Anchor:** Chapter 4 (*Simple Models of Walking and Running*: Limit Cycles, Simple Models of Walking) and Chapter 16 (*Algorithms for Limit Cycles*) in `raw-material/sources/mit-underactuated-toc.html`

## 1. Core Mechanism
Static flat-footed walking forces a robot's center of mass to remain over its support polygon at every millisecond, fighting gravity continuously and burning large amounts of actuator energy. **Passive dynamic walking** instead treats locomotion as a **limit cycle**—a repeating, closed periodic trajectory in state space where controlled forward falling is caught by each successive footstep.

In the canonical MIT 6.8210 **rimless wheel** model on a downhill slope $\gamma$ with spoke half-angle $\alpha$, gravity accelerates the wheel between heel strikes while each inelastic impact dissipates a fixed fraction $\cos^2(2\alpha)$ of rotational kinetic energy. Measuring the angular velocity $\omega_n$ once per stride (a **Poincaré return map**) yields an exponentially stable fixed point $\omega_*^2 = \cot^2(2\alpha)\frac{4g}{l}\sin(\gamma)\sin(\alpha)$ with **zero** actuator torque. Nearby step-to-step perturbations contract by $\cos^2(2\alpha)$ per stride.

## 2. Failure Mode and Boundary Condition
Limit-cycle stability is **orbital**, not global: it holds only inside the **basin of attraction** of the Poincaré map and requires sufficient gravitational energy input to clear the vertical apex on every step. If the slope $\gamma$ drops below a critical minimum angle $\gamma_{\text{crit}}$ where $\omega_*^2 \le \frac{2g}{l}(1 - \cos(\alpha - \gamma))$, the walker lacks enough kinetic energy to carry its center of mass over top-dead-center and stalls. Likewise, even on a valid slope, a large disturbance that drops $\omega_0$ below the apex-clearing threshold $\omega_{\min}$ exits the basin of attraction and causes an immediate fall.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/passive-dynamic-walking-limit-cycles.json`.
- Covers orbital stability and Poincaré return maps from MIT 6.8210 Chapters 4 and 16; rough terrain or level-ground walking requires active ankle push-off or foot placement to sustain energy and widen the capture basin.
- Verified deterministically in `labs/lab06_passive_dynamic_walking_limit_cycles.py` by simulating the rimless-wheel Poincaré return map and sweeping slope angle $\gamma$ and initial velocity $\omega_0$ to locate the exact stall/basin boundary.
