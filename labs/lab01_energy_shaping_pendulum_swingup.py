"""Zero-GPU Lab 01: Energy-Shaping Pendulum Swing-Up vs. Constant Torque Stall."""
from __future__ import annotations

import math


def wrap_angle_pi(theta: float) -> float:
    return (theta + math.pi) % (2.0 * math.pi) - math.pi


def run_pendulum(mode: str, u_max: float = 0.35, dt: float = 0.01, steps: int = 2000) -> tuple[float, float]:
    # Normalized pendulum: m=1, l=1, g=1 => peak gravity torque = 1.0, E_top = 1.0
    theta = 0.05  # near hanging down (theta=0 is down, theta=pi is up)
    thetadot = 0.0
    b = 0.02  # light damping
    e_top = 1.0
    max_height_deg = 0.0

    for _ in range(steps):
        if mode == "constant":
            u = u_max
        else:
            err_top = wrap_angle_pi(theta - math.pi)
            if abs(err_top) < 0.25 and abs(thetadot) < 1.2:
                # Local upright PD/LQR-like catch
                u = -6.0 * err_top - 3.0 * thetadot
            else:
                energy = 0.5 * thetadot * thetadot - math.cos(theta)
                u = -2.0 * thetadot * (energy - e_top)
            u = max(-u_max, min(u_max, u))

        thetaddot = u - math.sin(theta) - b * thetadot
        thetadot += thetaddot * dt
        theta += thetadot * dt
        height_deg = abs(math.degrees(wrap_angle_pi(theta)))
        if height_deg > max_height_deg:
            max_height_deg = height_deg

    final_err_deg = abs(math.degrees(wrap_angle_pi(theta - math.pi)))
    return max_height_deg, final_err_deg


def simulate() -> dict:
    const_max_deg, const_err_deg = run_pendulum("constant", u_max=0.35)
    shape_max_deg, shape_err_deg = run_pendulum("energy_shaping", u_max=0.35)

    return {
        "lab_id": "lab01_energy_shaping_pendulum_swingup",
        "topic": "Energy-Shaping Pendulum Swing-Up",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "u_max_fraction_of_gravity": 0.35,
            "constant_torque_max_angle_deg": round(const_max_deg, 2),
            "constant_torque_final_err_deg": round(const_err_deg, 2),
            "energy_shaping_max_angle_deg": round(shape_max_deg, 2),
            "energy_shaping_final_err_deg": round(shape_err_deg, 3),
            "upright_captured": shape_err_deg < 1.0,
        },
        "takeaway": (
            f"With motor torque capped at 35% of gravity, constant torque stalls at {const_max_deg:.1f} deg; "
            f"energy shaping pumps to {shape_max_deg:.1f} deg and locks upright within {shape_err_deg:.2f} deg."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
