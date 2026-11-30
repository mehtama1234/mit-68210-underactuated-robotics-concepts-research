# Why Pumping Natural Momentum Swings Up a Weak-Motor Pendulum Gravity Alone Blocks

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit68210-energy-shaping`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/mit-underactuated-toc.html`
- **SHA-256:** `1079c237088e43b94fa75d31f4cb71a6eb65d1027718bfcfea813ff005791985`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Energy-shaping control adds torque in the direction of velocity whenever total mechanical energy is below the upright target, then hands off to a local balancing controller near the top.
2. **Why it helps:** Pumping small bursts of energy across several swings accumulates enough kinetic energy to reach the upright peak even when the motor is far too weak to lift the arm statically.
3. **Why that matters (`boundary_constraint` limit):** Actuator torque limits make direct brute-force lifting physically impossible, forcing controllers to cooperate with natural gravity and inertia.
4. **Simple picture:** Pumping your legs on a playground swing in rhythm with gravity to climb higher than your legs could ever push you from a dead stop.
5. **Disproof test:** If you apply constant maximum torque in one fixed direction when motor strength is half of gravity, the pendulum stalls partway up and never reaches the top.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `weak`, `pump`, `swing`, `energy`, `top`
- **Question & purpose:** How can a weak motor lift a heavy pendulum all the way upside down when it cannot even hold the weight sideways?
- **Plain answer:** A weak motor pushing steadily in one direction stalls halfway up against gravity. Instead, push gently along the motion on each pass to pump extra energy into the swing until total energy matches the top. Once the pendulum coasts near the top, a gentle balance rule catches and holds it upright.
- **Answer-changing condition:** If the motor is already stronger than gravity, it can simply hoist the arm straight up in one direct move without pumping.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Rocking a car stuck in a snow rut back and forth in rhythm so momentum carries it over the lip.
- **What the analogy does NOT preserve:** Car tires rely on nonlinear snow friction, whereas an energy-shaping pendulum controller uses an exact closed-form mechanical energy formula to stop pumping right at the upright level.
- **Unfamiliar transfer puzzle:** A small acrobatic drone with limited thrust must flip through a narrow gap. Why does diving briefly to build speed before pitching up succeed when brute-force hovering upward fails?
- **Same mechanism:** Trading potential/kinetic energy along natural dynamics overcomes instantaneous actuator torque limits.

### Transfer Rubric

- **Strong:** Explains actuator torque limits, energy pumping along natural dynamics, and handing off to a local stabilizer near the upright equilibrium.
- **Partial:** Says swinging builds momentum without mentioning energy targeting and local top stabilization.
- **Misconception:** Thinks stronger feedback gains on a naive position error will lift a torque-limited pendulum straight up.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Underactuated system** | A mechanical system that cannot instantaneously accelerate in every direction due to fewer actuators or torque limits. |
| **Energy-shaping control** | Pumping or bleeding mechanical energy until the system enters the capture basin of a local upright stabilizer. |

### Evidence Boundaries

- **Boundaries:** Covers torque-limited swing-up from MIT 6.8210; exact friction damping requires matching the energy pump above friction losses.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/mit-underactuated-toc.html: Acrobot, Cart-Pole, and Swing-up Energy Shaping
