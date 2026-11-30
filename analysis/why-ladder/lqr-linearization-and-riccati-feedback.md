# Why Local Linearization Turns Nonlinear Balancing Into One Optimal Feedback Gain

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit68210-lqr-balancing`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/mit-underactuated-toc.html`
- **SHA-256:** `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Linear Quadratic Regulator (LQR) linearizes nonlinear robot dynamics around an upright point (or nominal trajectory) and solves the Riccati equation for the exact optimal linear feedback gain K.
2. **Why it helps:** Solving one small matrix equation automatically balances state error against motor effort across all coupled joints simultaneously—even in 10+ dimensions where hand-tuning PID gains fails.
3. **Why that matters (`feedback_or_delay` limit):** High-dimensional coupled systems like humanoids or quadrotors have cross-coupled dynamics where tuning one joint's gain destabilizes another.
4. **Simple picture:** Balancing a broomstick on your palm by moving your hand in exact proportion to both tilt angle and tilt speed, calculated once from the broom's length and weight.
5. **Disproof test:** Tilt the broomstick 60 degrees away from upright: the linear tangent approximation breaks down and pure linear LQR fails to catch it.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `tilt`, `small`, `cost`, `effort`, `balance`
- **Question & purpose:** How can a robot balance a ten-joint upright body automatically without an engineer hand-tuning dozens of fighting knobs?
- **Plain answer:** For any small tilt near upright, curved robot physics acts almost like a clean straight-line rule. Writing down a simple cost that weighs tilt error against motor effort lets one exact equation compute the best coupled balance rule for every joint at once. No manual knob guessing is needed.
- **Answer-changing condition:** Once a tilt grows large, the straight-line approximation stops matching the real curved physics and nonlinear planning must take over.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Zooming in on a tiny piece of a curved road until it looks straight so simple steering corrections hold the lane cleanly.
- **What the analogy does NOT preserve:** Driving a straight lane has one steering wheel, whereas LQR automatically computes coupled cross-terms across every joint and velocity simultaneously.
- **Unfamiliar transfer puzzle:** A reusable rocket balances vertically during landing with coupled pitch, lateral drift, and gimbal angle. Why does one LQR matrix outperform three separate hand-tuned single-axis controllers?
- **Same mechanism:** LQR accounts for cross-coupling between lateral position and pitch angle while minimizing a unified state-and-fuel quadratic cost.

### Transfer Rubric

- **Strong:** Explains local linearization around hover plus Riccati optimal gain handling coupled states and actuator effort tradeoffs, noting large-angle limits.
- **Partial:** Says LQR is optimal without naming local linearization or cross-coupled state handling.
- **Misconception:** Thinks LQR works globally for arbitrarily large flips and 180-degree swings.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Linear Quadratic Regulator (LQR)** | The exact optimal linear feedback law minimizing quadratic state error plus control effort on linearized dynamics. |
| **Algebraic Riccati Equation** | The matrix equation whose solution gives both the optimal feedback gain and a local Lyapunov cost-to-go bowl. |

### Evidence Boundaries

- **Boundaries:** Covers infinite-horizon and time-varying LQR from MIT 6.8210; ignores hard actuator saturation limits unless paired with MPC.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/mit-underactuated-toc.html: Linear Quadratic Regulators
