# Why Optimizing States and Controls Together Beats Shooting Forward From Start to Finish

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit68210-direct-collocation`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/mit-underactuated-toc.html`
- **SHA-256:** `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Direct collocation makes both the trajectory states x(t_k) and controls u(t_k) explicit decision variables linked by local spline physics constraints instead of integrating forward from t=0 in one long shooting chain.
2. **Why it helps:** Local constraints create sparse banded gradients and avoid exponential sensitivity (butterfly effect) where a tiny tweak at t=0 wildly explodes the endpoint at t=T.
3. **Why that matters (`feedback_or_delay` limit):** Long-horizon forward shooting gets numerically ill-conditioned on unstable systems like balancing robots, causing optimizers to stall or diverge.
4. **Simple picture:** Drawing a smooth curve between two cities by pinning thumbtacks every mile and adjusting neighboring tacks locally, instead of aiming a cannon from mile zero and praying it lands 100 miles away.
5. **Disproof test:** If you use too few time knots on a fast-oscillating motion, the smooth cubic spline between knots can violate real physics mid-segment even when all knot constraints read zero error.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `aim`, `pin`, `path`, `local`, `wild`
- **Question & purpose:** Why is aiming a long robot motion strictly from the starting point so fragile compared to pinning checkpoints along the whole path?
- **Plain answer:** When you aim an unstable robot strictly from step zero, a tiny nudge at the start explodes into a wild miss ten seconds later. Instead, drop checkpoint pins every fraction of a second along the whole path and ask each neighbor pair to obey local physics. Adjusting local pins together stays calm and finds long smooth paths fast.
- **Answer-changing condition:** If checkpoints are spaced too far apart during sharp impacts or fast spins, the path can cheat physics between pins.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Planning a cross-country road trip by picking major highway junctions first instead of choosing one fixed steering angle in your driveway.
- **What the analogy does NOT preserve:** Road junctions are static map points, whereas collocation enforces continuous differential equations (velocities and accelerations) across every knot pair.
- **Unfamiliar transfer puzzle:** A spacecraft trajectory planner tries to optimize a 6-month slingshot around Mars by tweaking only initial thruster burns at launch, and the solver diverges wildly. Why does transcribing intermediate positions + burns as joint variables fix convergence?
- **Same mechanism:** Joint state-control transcription breaks exponential forward-integration sensitivity into sparse local defect constraints.

### Transfer Rubric

- **Strong:** Identifies exponential sensitivity of single-shooting on unstable/long horizons and explains how direct collocation uses sparse local physics constraints across knots.
- **Partial:** Says breaking the path into segments is easier without mentioning sensitivity explosion or sparsity.
- **Misconception:** Thinks direct collocation ignores real physics because it does not integrate sequentially from t=0 during every step.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Direct collocation** | Trajectory optimization that treats both states and controls at knot points as variables linked by local physics defects. |
| **Single shooting sensitivity** | Exponential amplification of early control changes over long unstable rollouts. |

### Evidence Boundaries

- **Boundaries:** Covers smooth trajectory optimization from MIT 6.8210; hybrid impacts require mode-sequence or contact-implicit extensions.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/mit-underactuated-toc.html: Trajectory Optimization and Direct Collocation
