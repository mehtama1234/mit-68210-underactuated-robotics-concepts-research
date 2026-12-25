# Passive Walking Sustains Motion Through Gravity-Powered Limit Cycles

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Topic Slug:** `passive-dynamic-walking-limit-cycles`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/passive-dynamic-walking-limit-cycles.json`
- **Course Anchor:** Chapter 4 (*Simple Models of Walking and Running*: Limit Cycles, Simple Models of Walking) and Chapter 16 (*Algorithms for Limit Cycles*) in `raw-material/sources/mit-underactuated-toc.html`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`

**Why can an unpowered legged walker settle into a steady downhill stride without any motors or balance sensors?**

## 1. Core Mechanism
Static flat-footed walking forces a robot's center of mass to stay over its foot support at every instant, fighting gravity continuously and burning large amounts of motor energy. Passive dynamic walking instead treats walking as a limit cycle—a repeating, closed periodic loop in state space where controlled forward falling is caught by each next footstep.

In the MIT 6.8210 rimless wheel model on a downhill slope $\gamma$ with spoke half-angle $\alpha$, gravity speeds up the wheel between heel strikes while each impact removes a fixed fraction $\cos^2(2\alpha)$ of rotational kinetic energy. Sampling the angular speed $\omega_n$ once per stride (a Poincaré return map) yields a stable fixed point $\omega_*^2 = \cot^2(2\alpha)\frac{4g}{l}\sin(\gamma)\sin(\alpha)$ with zero motor torque. Nearby step-to-step disturbances shrink by $\cos^2(2\alpha)$ each stride.

## 2. Failure Mode and Boundary Condition
Limit-cycle stability is orbital, not global: it holds only inside the basin of attraction of the Poincaré map and requires enough gravitational energy per step to carry the wheel over top-dead-center. If the slope $\gamma$ falls below a critical angle $\gamma_{\text{crit}}$ where $\omega_*^2 \le \frac{2g}{l}(1 - \cos(\alpha - \gamma))$, the walker stalls before clearing the vertical apex. Even on a valid slope, a disturbance that drops $\omega_0$ below the apex-clearing speed $\omega_{\min}$ exits the basin and stalls immediately.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-underactuated-toc.html` and `analysis/why-ladder/passive-dynamic-walking-limit-cycles.json`.
- Covers orbital stability and Poincaré return maps from MIT 6.8210 Chapters 4 and 16; rough ground or level walking requires active ankle push-off or foot placement to add energy and widen the capture basin.
- Verified deterministically in `labs/lab06_passive_dynamic_walking_limit_cycles.py` on a $6^\circ$ slope ($\alpha = 0.35\text{ rad}$): perturbations above $\omega_{\min} = 0.766\text{ rad/s}$ contract by $0.585\times$ per step back to $\omega_* = 1.408\text{ rad/s}$, while slopes at $1^\circ$–$2^\circ$ or speeds below $\omega_{\min}$ stall on step 0.
