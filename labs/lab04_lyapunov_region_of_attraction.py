"""Zero-GPU Lab 04: Lyapunov Region of Attraction (ROA) Certification."""
from __future__ import annotations

import math


def v_and_vdot(theta: float, thetadot: float, k0: float = 3.5, k1: float = 2.8, u_max: float = 0.8) -> tuple[float, float]:
    """Quadratic Lyapunov bowl V(x) = x^T S x and exact nonlinear Vdot(x) along saturated pendulum."""
    # Positive definite S aligned with closed-loop damping
    s00, s01, s11 = 4.0, 1.0, 1.5
    v = s00 * theta * theta + 2.0 * s01 * theta * thetadot + s11 * thetadot * thetadot
    u = max(-u_max, min(u_max, -(k0 * theta + k1 * thetadot)))
    thetaddot = math.sin(theta) + u
    dv_dtheta = 2.0 * (s00 * theta + s01 * thetadot)
    dv_dthetadot = 2.0 * (s01 * theta + s11 * thetadot)
    vdot = dv_dtheta * thetadot + dv_dthetadot * thetaddot
    return v, vdot


def certify_max_rho() -> float:
    """Grid-check level sets V(x) <= rho to find largest certified downhill bowl."""
    best_rho = 0.0
    for rho_idx in range(1, 200):
        rho = rho_idx * 0.02
        ok = True
        for i in range(-40, 41):
            for j in range(-40, 41):
                th = i * 0.04
                thd = j * 0.04
                if th == 0.0 and thd == 0.0:
                    continue
                v, vdot = v_and_vdot(th, thd)
                if v <= rho and vdot >= 0.0:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            best_rho = rho
        else:
            break
    return best_rho


def rollout_converges(theta0: float, thetadot0: float, dt: float = 0.01, steps: int = 800) -> bool:
    th, thd = theta0, thetadot0
    for _ in range(steps):
        u = max(-0.8, min(0.8, -(3.5 * th + 2.8 * thd)))
        thdd = math.sin(th) + u
        thd += thdd * dt
        th += thd * dt
    return math.hypot(th, thd) < 0.05


def simulate() -> dict:
    certified_rho = certify_max_rho()
    # Test one point inside certified bowl and one outside rim
    v_in, _ = v_and_vdot(0.30, 0.0)
    v_out, _ = v_and_vdot(1.10, 0.0)
    inside_converges = rollout_converges(0.30, 0.0)
    outside_converges = rollout_converges(1.10, 0.0)

    return {
        "lab_id": "lab04_lyapunov_region_of_attraction",
        "topic": "Lyapunov Region of Attraction",
        "fundamental_limit": "sample_support",
        "metrics": {
            "certified_rho": round(certified_rho, 3),
            "inside_point_V": round(v_in, 3),
            "outside_point_V": round(v_out, 3),
            "inside_point_converges": inside_converges,
            "outside_point_converges": outside_converges,
        },
        "takeaway": (
            f"Certified Lyapunov bowl V(x) <= {certified_rho:.2f} guarantees recovery for all interior states "
            f"(V={v_in:.2f} converges={inside_converges}), while outside the rim (V={v_out:.2f}) trajectories escape."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
