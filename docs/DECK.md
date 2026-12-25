# Underactuated Robots Master Gravity and Momentum Through Six Core Control Mechanisms

- **Repository:** `mit-68210-underactuated-robotics-concepts-research`
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Lab Verification Source:** `data/exports/lab-verification-results.json`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`

**Why do standard motor controllers fail on underactuated robots, and what six physical principles replace brute-force force?**

---

## Slide 1: The Underactuated Control Problem
- **Thesis:** Underactuated robots have fewer motors than moving axes, so controllers must guide natural dynamics rather than overpowering gravity at every instant.
- **Evidence Base:** Six deep surveys (`research/deep-surveys/*.md`) and six deterministic Python labs (`labs/lab01`–`lab06`) pinned to MIT 6.8210.

## Slide 2: Weak Motors Swing Upright by Pumping Energy (`lab01`)
- **Why:** A motor capped at $35\%$ of peak gravity torque cannot hold a pendulum sideways, stalling at $38.22^\circ$ ($172.89^\circ$ final error) under constant push.
- **Mechanism:** Pushing in the direction of velocity ($u = -k_e \dot{\theta}(E - E_d)$) adds mechanical energy each pass until the swing reaches $180.0^\circ$ ($0.0^\circ$ final error).

## Slide 3: Linear Feedback Balances Coupled Joints Near Equilibrium (`lab02`)
- **Why:** Separate single-joint loops fight each other on coupled multi-joint bodies, while linearizing around the upright point yields one coordinated gain $K = [4.317, 3.104]$.
- **Boundary:** Stabilizes a $10^\circ$ tilt to $0.0001^\circ$ error, but fails at $70^\circ$ ($99.24^\circ$ error) where straight-line approximations break down.

## Slide 4: Direct Collocation Stops Unstable Planning Blow-Up (`lab03`)
- **Why:** Forward shooting from $t = 0$ amplifies early command errors exponentially on unstable systems ($\lambda = 1.5$), reaching $273.26\times$ sensitivity at $6\text{ s}$.
- **Mechanism:** Placing both states and commands at $N$ knots with local spline checks keeps coupling bounded at $1.0375$ (a $263.4\times$ sensitivity reduction).

## Slide 5: Lyapunov Level Sets Certify Continuous Recovery Zones (`lab04`)
- **Why:** Random simulation checks can miss narrow failure pockets in continuous state spaces.
- **Mechanism:** A scalar function $V(x) = x^T S x$ that strictly drops inside $V(x) \le 0.52$ proves convergence for every interior state ($V = 0.36$ converges; $V = 4.84$ escapes).

## Slide 6: Dense Dynamic Programming Hits a Memory Wall (`lab05`)
- **Why:** Grid storage scales exponentially as $k^d$ when each added joint brings two state dimensions.
- **Verified Crossover:** At $k = 50$ points per axis, exact 2D value iteration works cleanly ($2{,}500$ cells; origin $0.0$, offset $4.4945$), but crosses $1\text{ GB}$ RAM at $d = 5$ ($3.125 \times 10^8$ cells, $2.5\text{ GB}$). Decoupled 2D subsystems stay under $20{,}000$ cells up to $d = 12$.

## Slide 7: Passive Walking Rides Gravity-Powered Limit Cycles (`lab06`)
- **Why:** Static flat-footed balance burns motor power fighting gravity every millisecond.
- **Mechanism:** On a $6^\circ$ downhill slope ($\alpha = 0.35\text{ rad}$) with zero motor torque, perturbations above $\omega_{\min} = 0.766\text{ rad/s}$ shrink by $0.585\times$ per step back to $\omega_* = 1.408\text{ rad/s}$; slopes of $1^\circ$–$2^\circ$ stall on step $0$.
