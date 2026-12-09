"""Zero-GPU Lab 03: Direct Collocation vs. Single-Shooting Exponential Sensitivity."""
from __future__ import annotations

import math


def single_shooting_sensitivity(lam: float, horizon_s: float, dt: float = 0.05) -> float:
    """Endpoint sensitivity dx(T)/du(0) for unstable mode xdot = lam * x + u."""
    # Exact discrete sensitivity after N steps of Euler: dt * (1 + lam*dt)^(N-1)
    n_steps = int(round(horizon_s / dt))
    return dt * ((1.0 + lam * dt) ** (n_steps - 1))


def collocation_local_coupling(lam: float, dt: float = 0.05) -> float:
    """Maximum local defect sensitivity between adjacent collocation knots (k, k+1)."""
    # Trapezoidal defect: x_{k+1} - x_k - 0.5*dt*(lam*x_k + u_k + lam*x_{k+1} + u_{k+1}) = 0
    return abs(1.0 + 0.5 * dt * lam)


def simulate() -> dict:
    lam = 1.5  # unstable pole (like inverted pendulum growth rate)
    sens_2s = single_shooting_sensitivity(lam, 2.0)
    sens_6s = single_shooting_sensitivity(lam, 6.0)
    local_colloc = collocation_local_coupling(lam)

    return {
        "lab_id": "lab03_direct_collocation_trajectory_optimization",
        "topic": "Direct Collocation vs. Single Shooting",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "unstable_pole": lam,
            "single_shooting_sens_2s": round(sens_2s, 3),
            "single_shooting_sens_6s": round(sens_6s, 2),
            "collocation_local_coupling": round(local_colloc, 4),
            "sensitivity_explosion_ratio": round(sens_6s / local_colloc, 1),
        },
        "takeaway": (
            f"Over a 6 s unstable rollout, single-shooting sensitivity explodes to {sens_6s:.1f}x, "
            f"while direct collocation keeps every local knot constraint bounded at {local_colloc:.3f}."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
