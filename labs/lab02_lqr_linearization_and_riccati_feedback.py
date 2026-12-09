"""Zero-GPU Lab 02: LQR Linearization & Riccati Feedback vs. Large-Angle Breakdown."""
from __future__ import annotations

import math


def care_2x2_inverted_pendulum(q0: float = 10.0, q1: float = 1.0, r: float = 1.0) -> tuple[float, float, float, float, float]:
    """Integrate differential Riccati equation backward to steady state for xdot = [[0,1],[1,0]]x + [0,1]u."""
    s00, s01, s11 = 1.0, 0.0, 1.0
    dt = 0.005
    for _ in range(4000):
        # Sdot = -(A^T S + S A - S B R^-1 B^T S + Q)
        # A = [[0, 1], [1, 0]], B = [0, 1]^T
        inv_r = 1.0 / r
        ds00 = -(2.0 * s01 - (s01 * s01) * inv_r + q0)
        ds01 = -(s00 + s11 - (s01 * s11) * inv_r)
        ds11 = -(2.0 * s01 - (s11 * s11) * inv_r + q1)
        s00 -= ds00 * dt
        s01 -= ds01 * dt
        s11 -= ds11 * dt
    k0 = s01 / r
    k1 = s11 / r
    return k0, k1, s00, s01, s11


def simulate_lqr_from_angle(init_deg: float, k0: float, k1: float, u_max: float = 0.8, dt: float = 0.01, steps: int = 800) -> float:
    """Simulate nonlinear inverted pendulum (theta=0 is upright: thetaddot = sin(theta) + u)."""
    theta = math.radians(init_deg)
    thetadot = 0.0
    for _ in range(steps):
        u = -(k0 * theta + k1 * thetadot)
        u = max(-u_max, min(u_max, u))
        thetaddot = math.sin(theta) + u
        thetadot += thetaddot * dt
        theta += thetadot * dt
    return abs(math.degrees(theta))


def simulate() -> dict:
    k0, k1, _, _, _ = care_2x2_inverted_pendulum()
    small_tilt_final_deg = simulate_lqr_from_angle(10.0, k0, k1)
    large_tilt_final_deg = simulate_lqr_from_angle(70.0, k0, k1)

    return {
        "lab_id": "lab02_lqr_linearization_and_riccati_feedback",
        "topic": "LQR Linearization and Riccati Feedback",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "riccati_gain_k0": round(k0, 3),
            "riccati_gain_k1": round(k1, 3),
            "init_10deg_final_err_deg": round(small_tilt_final_deg, 4),
            "init_70deg_final_err_deg": round(large_tilt_final_deg, 2),
            "small_tilt_stabilized": small_tilt_final_deg < 0.1,
            "large_tilt_failed": large_tilt_final_deg > 90.0,
        },
        "takeaway": (
            f"Riccati LQR gain K=[{k0:.2f}, {k1:.2f}] stabilizes a 10-deg tilt to {small_tilt_final_deg:.4f} deg, "
            f"but fails on a 70-deg tilt ({large_tilt_final_deg:.1f} deg) where linearization and torque limits break down."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
