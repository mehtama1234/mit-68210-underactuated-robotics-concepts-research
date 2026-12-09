# Why Pumping Natural Momentum Swings Up a Weak-Motor Pendulum Gravity Alone Blocks

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** weak, pump, swing, energy, top

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a weak motor lift a heavy pendulum all the way upside down when it cannot even hold the weight sideways?

A weak motor pushing steadily in one direction stalls halfway up against gravity. Instead, push gently along the motion on each pass to pump extra energy into the swing until total energy matches the top. Once the pendulum coasts near the top, a gentle balance rule catches and holds it upright. If the motor is stronger than gravity, it can hoist straight up without pumping.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Energy-shaping control adds torque in the direction of velocity whenever total mechanical energy is below the upright target, then hands off to a local balancing controller near the top.
2. **Why it helps:** Pumping small bursts of energy across several swings accumulates enough kinetic energy to reach the upright peak even when the motor is far too weak to lift the arm statically.
3. **Why that matters:** Actuator torque limits make direct brute-force lifting physically impossible, forcing controllers to cooperate with natural gravity and inertia.
4. **Simple picture:** Pumping your legs on a playground swing in rhythm with gravity to climb higher than your legs could ever push you from a dead stop.
5. **What would disprove it:** Apply constant maximum torque in one fixed direction when motor strength is 35 percent of peak gravity torque: the pendulum stalls partway up and never reaches the top.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Rocking a car stuck in a snow rut back and forth in rhythm so momentum carries it over the lip.
- **Where the analogy breaks:** Car tires rely on nonlinear snow friction, whereas an energy-shaping pendulum controller uses an exact closed-form mechanical energy formula to stop pumping right at the upright level.
- **Boundary / counterexample:** If joint friction drains more energy per swing than the torque-limited motor can inject, the pendulum cannot reach the upright energy level.
- **Transfer puzzle:** A small acrobatic drone with limited thrust must flip through a narrow gap. *Why does diving briefly to build speed before pitching up succeed when brute-force hovering upward fails?*
  - *Strong answer:* Explains actuator torque limits, energy pumping along natural dynamics, and handing off to a local stabilizer near the upright equilibrium.
  - *Common misconception:* Thinks stronger feedback gains on a naive position error will lift a torque-limited pendulum straight up.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Underactuated system** (A mechanical system that cannot instantaneously accelerate in every direction due to fewer actuators or torque limits.), **Energy-shaping control** (Pumping or bleeding mechanical energy until the system enters the capture basin of a local upright stabilizer.)
- **Source:** `research/deep-surveys/energy-shaping-pendulum-swingup.md` (SHA-256: `483c6ca3eafd101d…`)
- **What proof does not establish:** Frictionless energy-shaping equations alone fail if unmodeled damping exceeds the motor's per-swing energy injection.
