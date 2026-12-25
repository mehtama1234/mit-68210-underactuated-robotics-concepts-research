# Robots With Fewer Motors Than Motions Succeed by Shaping Natural Physics Instead of Fighting It

- **Course:** MIT 6.8210 Underactuated Robotics — First-Principles Control & Dynamics
- **Primary Source:** `raw-material/sources/mit-underactuated-toc.html` (SHA-256: `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`, `selected_sections_read`)
- **Lab Verification Source:** `data/exports/lab-verification-results.json`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`

**Why can a robot with weak or missing joint motors still swing upright, walk downhill, and balance multi-joint bodies when brute-force control stalls or blows up?**

## 1. Executive Thesis
Underactuated machines have fewer independent motors than degrees of motion. Brute-force position tracking fails on these machines because gravity, momentum, and joint coupling cannot be canceled directly at every instant. Across six core mechanisms from MIT 6.8210, reliable control comes from working with natural motion: pumping energy until a swing reaches upright, stabilizing locally near the target angle, certifying safe recovery sets, breaking long plans into local knot checks, avoiding dense full-state grids, and riding gravity-powered limit cycles.

## 2. Six Verified Mechanisms and Quantitative Boundaries

| Mechanism | Fundamental Limit | Verified Lab Result | Boundary Condition |
| :--- | :--- | :--- | :--- |
| **Energy-Shaping Swing-Up** (`lab01`) | `boundary_constraint` | With motor torque capped at $35\%$ of gravity, constant torque stalls at $38.22^\circ$ ($172.89^\circ$ error); energy pumping reaches $180.0^\circ$ ($0.0^\circ$ error). | Fails if joint friction drains more energy per half-swing than the motor can add. |
| **LQR Linearization & Riccati** (`lab02`) | `feedback_or_delay` | Gain $K = [4.317, 3.104]$ brings a $10^\circ$ tilt to $0.0001^\circ$ error, but fails on a $70^\circ$ tilt ($99.24^\circ$ error). | Valid only near the straight-line balance point where torque limits do not saturate. |
| **Direct Collocation** (`lab03`) | `feedback_or_delay` | Over a $6\text{ s}$ unstable rollout ($\lambda = 1.5$), single-shooting sensitivity explodes to $273.26\times$, while collocation keeps local coupling at $1.0375$ ($263.4\times$ ratio). | Sparse time knots or sharp impacts break smooth curve assumptions between knots. |
| **Lyapunov Region of Attraction** (`lab04`) | `sample_support` | Certified level set $V(x) \le 0.52$ guarantees recovery inside ($V = 0.36$ converges), while outside states escape ($V = 4.84$). | Unmodeled friction, delay, or mass errors shrink the true physical recovery zone. |
| **Curse of Dimensionality in DP** (`lab05`) | `boundary_constraint` | Exact 2D value iteration converges (origin $0.0$, offset $4.4945$), but at $k = 50$ points per axis, dense grids hit the $1\text{ GB}$ RAM wall at $d = 5$ ($3.125 \times 10^8$ cells, $2.5\text{ GB}$). | Only subsystem decoupling (under $20{,}000$ cells up to $d = 12$) avoids exponential grid growth. |
| **Passive Dynamic Walking** (`lab06`) | `boundary_constraint` | On a $6^\circ$ slope ($\alpha = 0.35\text{ rad}$), zero-torque perturbations above $\omega_{\min} = 0.766\text{ rad/s}$ contract by $0.585\times$ per step back to $\omega_* = 1.408\text{ rad/s}$. | Slopes of $1^\circ$–$2^\circ$ or initial speeds below $\omega_{\min}$ stall on step $0$. |

## 3. How the Six Mechanisms Fit Together
1. **Global Reach Without Full Grids:** Dense dynamic programming (`lab05`) gives globally optimal rules in 2D ($2{,}500$ cells), but collapses past $d = 4$ dimensions. High-dimensional robots replace full grids with energy shaping (`lab01`) or direct collocation (`lab03`) to plan feasible paths without exponential memory growth or forward-shooting blow-up.
2. **Local Capture and Formal Safety:** Once a swing or planned path enters the neighborhood of a target balance point, Riccati LQR (`lab02`) coordinates all coupled joints at once. Lyapunov level sets (`lab04`) then prove which continuous states around that point are guaranteed to settle back to balance rather than relying on random test runs.
3. **Zero-Torque Periodic Motion:** Where static balance wastes energy fighting gravity, passive dynamic walking (`lab06`) turns forward falling into a repeating limit cycle whose step-to-step contraction ($0.585\times$ on a $6^\circ$ slope) stabilizes motion without motors.

## 4. Evidence and Verification Grounding
- **Deep Surveys:** `research/deep-surveys/energy-shaping-pendulum-swingup.md`, `lqr-linearization-and-riccati-feedback.md`, `direct-collocation-trajectory-optimization.md`, `lyapunov-region-of-attraction.md`, `curse-of-dimensionality-dynamic-programming.md`, and `passive-dynamic-walking-limit-cycles.md`.
- **Deterministic Labs:** `labs/run_all_labs.py` executes `lab01` through `lab06` with zero GPU requirements and writes verified metrics to `data/exports/lab-verification-results.json`.
