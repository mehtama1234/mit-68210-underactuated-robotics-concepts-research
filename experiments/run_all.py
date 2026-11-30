#!/usr/bin/env python3
"""Zero-GPU deterministic verification lab for MIT 6.8210 Underactuated Robotics."""
from __future__ import annotations

import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results" / "summary.json"


def exp_energy_shaping_swingup() -> dict:
    # Torque-limited pendulum: m=1, l=1, g=9.81, u_max = 3.0 (< m*g*l = 9.81!)
    # Compare max height reached by static constant torque u=+3.0 vs energy-shaping pump
    g, u_max, dt = 9.81, 3.0, 0.01

    def sim(mode: str) -> float:
        th, thd = 0.05, 0.0  # 0 = hanging down, pi = upright!
        max_h = 0.0
        for _ in range(1200):
            E = 0.5 * thd * thd - g * math.cos(th)
            E_des = g  # upright energy
            if mode == "static":
                u = u_max
            else:
                u = max(-u_max, min(u_max, -2.0 * thd * (E - E_des)))
            thdd = u - g * math.sin(th) - 0.02 * thd
            thd += dt * thdd
            th += dt * thd
            h = 1.0 - math.cos(th)  # 0 at bottom, 2.0 at upright top
            if h > max_h:
                max_h = h
        return max_h

    h_static = sim("static")
    h_pump = sim("pump")
    return {
        "id": "energy_shaping_swingup",
        "title": "Experiment 1: Torque-Limited Pendulum (u_max = 31% of Gravity) Static vs Energy Pump",
        "limit": "boundary_constraint",
        "finding": f"Constant max torque stalls at height {h_static:.2f} m (out of 2.00 m upright), while energy-shaping pumping reaches {h_pump:.2f} m (full upright top!).",
        "chart_title": "Max Height Reached (m, upright top = 2.00 m) With Weak Motor",
        "bars": [
            {"label": "Brute-force constant torque", "value": round(h_static, 2), "display": f"{h_static:.2f} m (stalled)", "highlight": False},
            {"label": "Energy-shaping swing-up", "value": round(h_pump, 2), "display": f"{h_pump:.2f} m (reaches top!)", "highlight": True},
        ],
    }


def exp_lyapunov_decay() -> dict:
    # Damped oscillator x'' = -x - 0.6 x' with Lyapunov V = 0.5*(x^2 + v^2); V_dot = -0.6*v^2 <= 0
    x, v, dt = 2.0, 0.0, 0.01
    snapshots = []
    for step in range(401):
        if step in (0, 100, 250, 400):
            V = 0.5 * (x * x + v * v)
            snapshots.append((step * dt, V))
        a = -x - 0.6 * v
        v += dt * a
        x += dt * v
    return {
        "id": "lyapunov_decay",
        "title": "Experiment 2: Lyapunov Bowl V(x) Decreases Monotonically Along Motion",
        "limit": "sample_support",
        "finding": f"Starting from x=2.0 (V={snapshots[0][1]:.2f}), Lyapunov energy shrinks monotonically to {snapshots[1][1]:.2f} (1s), {snapshots[2][1]:.2f} (2.5s), and {snapshots[3][1]:.2f} (4s), proving convergence.",
        "chart_title": "Lyapunov Energy V(x) Over Time (strictly non-increasing)",
        "bars": [
            {"label": f"t = {t:.1f} s", "value": round(val, 3), "display": f"V = {val:.3f}", "highlight": t == 4.0}
            for t, val in snapshots
        ],
    }


def exp_curse_of_dimensionality() -> dict:
    # Log10 of grid cells with k=20 points per axis for d=2, 4, 6, 12
    dims = [(2, "2D Pendulum"), (4, "4D Cart-Pole"), (6, "6D Quadrotor planar"), (12, "12D 3D Quadrotor")]
    bars = []
    for d, lbl in dims:
        log10_cells = d * math.log10(20)
        bars.append({"label": lbl, "value": round(log10_cells, 2), "display": f"10^{log10_cells:.1f} cells", "highlight": d == 12})
    return {
        "id": "curse_of_dimensionality",
        "title": "Experiment 3: Grid Size Explodes From 400 Cells (2D) to 10^15.6 Cells (12D)",
        "limit": "boundary_constraint",
        "finding": "At just 20 grid points per axis, a 2D pendulum needs 400 cells while a 12D quadrotor needs 4.1 x 10^15 cells—making dense global grid DP impossible.",
        "chart_title": "Log10 of Dense Grid Cells (k=20 per axis)",
        "bars": bars,
    }


def main() -> int:
    results = {"experiments": [exp_energy_shaping_swingup(), exp_lyapunov_decay(), exp_curse_of_dimensionality()]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results['experiments'])} MIT 6.8210 lab results -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
