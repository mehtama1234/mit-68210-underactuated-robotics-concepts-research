"""Zero-GPU Lab 06: Passive Dynamic Walking & Poincare Limit Cycles (Rimless Wheel)."""
from __future__ import annotations

import math


def apex_threshold_omega_sq(alpha: float, gamma: float, g: float = 9.81, leg_len: float = 1.0) -> float:
    """Minimum omega^2 just after impact required to clear the vertical apex (if gamma < alpha)."""
    if gamma >= alpha:
        return 0.0
    return (2.0 * g / leg_len) * (1.0 - math.cos(alpha - gamma))


def fixed_point_omega_sq(alpha: float, gamma: float, g: float = 9.81, leg_len: float = 1.0) -> float:
    """Exact Poincare fixed point omega_*^2 for rimless wheel on slope gamma."""
    c2 = math.cos(2.0 * alpha) ** 2
    delta_pe_term = (4.0 * g / leg_len) * math.sin(gamma) * math.sin(alpha)
    return (c2 / (1.0 - c2)) * delta_pe_term


def rollout_poincare(
    omega0: float,
    alpha: float,
    gamma: float,
    steps: int = 12,
    g: float = 9.81,
    leg_len: float = 1.0,
) -> tuple[bool, float, int]:
    """Simulate step-to-step Poincare map; returns (survived_all_steps, final_omega, steps_completed)."""
    c2 = math.cos(2.0 * alpha) ** 2
    delta_pe = (4.0 * g / leg_len) * math.sin(gamma) * math.sin(alpha)
    w_sq_min = apex_threshold_omega_sq(alpha, gamma, g, leg_len)

    w_sq = omega0 * omega0
    for step in range(steps):
        if w_sq <= w_sq_min:
            return False, math.sqrt(max(0.0, w_sq)), step
        w_sq = c2 * (w_sq + delta_pe)
    return True, math.sqrt(w_sq), steps


def simulate() -> dict:
    alpha = 0.35  # ~20 deg spoke half-angle
    contraction_rate = math.cos(2.0 * alpha) ** 2

    # 1) Slope sweep to find stall-to-limit-cycle crossover
    slope_sweep = []
    for gamma_deg in (1.0, 2.0, 3.0, 4.0, 6.0, 8.0):
        gamma = math.radians(gamma_deg)
        w_star_sq = fixed_point_omega_sq(alpha, gamma)
        w_min_sq = apex_threshold_omega_sq(alpha, gamma)
        sustains = w_star_sq > w_min_sq
        slope_sweep.append({
            "slope_deg": gamma_deg,
            "omega_star": round(math.sqrt(w_star_sq), 3),
            "omega_min_apex": round(math.sqrt(w_min_sq), 3),
            "sustains_limit_cycle": sustains,
        })

    # 2) Basin-of-attraction check at nominal slope gamma = 6 deg
    gamma_nom = math.radians(6.0)
    w_star = math.sqrt(fixed_point_omega_sq(alpha, gamma_nom))
    w_min = math.sqrt(apex_threshold_omega_sq(alpha, gamma_nom))
    in_basin_ok, w_after_high, _ = rollout_poincare(w_star * 1.4, alpha, gamma_nom, steps=12)
    out_basin_ok, _, fail_step = rollout_poincare(w_min * 0.85, alpha, gamma_nom, steps=12)

    return {
        "lab_id": "lab06_passive_dynamic_walking_limit_cycles",
        "topic": "Passive Dynamic Walking and Limit Cycles",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "spoke_half_angle_rad": alpha,
            "poincare_contraction_factor": round(contraction_rate, 4),
            "nominal_6deg_omega_star": round(w_star, 3),
            "nominal_6deg_omega_min": round(w_min, 3),
            "perturbed_high_converged": in_basin_ok,
            "perturbed_high_final_omega": round(w_after_high, 3),
            "below_basin_survived": out_basin_ok,
            "below_basin_fail_step": fail_step,
            "slope_sweep": slope_sweep,
        },
        "takeaway": (
            f"On a 6-deg slope with zero torque, perturbations above omega_min={w_min:.2f} rad/s contract by "
            f"{contraction_rate:.2f}x per step back to omega*={w_star:.2f} rad/s; below omega_min or below "
            f"the critical slope crossover, the walker stalls on step {fail_step}."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
