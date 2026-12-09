"""Zero-GPU Lab 05: Curse of Dimensionality in Grid-Based Dynamic Programming."""
from __future__ import annotations

import math


def solve_2d_value_iteration(k: int = 15, dt: float = 0.15, iters: int = 35) -> tuple[float, float]:
    """Exact tabular value iteration on a 2D double-integrator grid [-1, 1]^2."""
    xs = [-1.0 + 2.0 * i / (k - 1) for i in range(k)]
    vs = [-1.0 + 2.0 * j / (k - 1) for j in range(k)]
    actions = (-1.0, 0.0, 1.0)
    gamma = 0.92
    v_table = [[0.0 for _ in range(k)] for _ in range(k)]

    def interp_v(x: float, v: float) -> float:
        xc = max(-1.0, min(1.0, x))
        vc = max(-1.0, min(1.0, v))
        fx = (xc + 1.0) * 0.5 * (k - 1)
        fv = (vc + 1.0) * 0.5 * (k - 1)
        i0 = min(k - 2, int(fx))
        j0 = min(k - 2, int(fv))
        tx = fx - i0
        tv = fv - j0
        return (
            (1 - tx) * (1 - tv) * v_table[i0][j0]
            + tx * (1 - tv) * v_table[i0 + 1][j0]
            + (1 - tx) * tv * v_table[i0][j0 + 1]
            + tx * tv * v_table[i0 + 1][j0 + 1]
        )

    for _ in range(iters):
        new_v = [[0.0 for _ in range(k)] for _ in range(k)]
        for i, x in enumerate(xs):
            for j, v in enumerate(vs):
                best = float("inf")
                for u in actions:
                    nx = x + v * dt + 0.5 * u * dt * dt
                    nv = v + u * dt
                    stage_cost = x * x + 0.5 * v * v + 0.05 * u * u
                    cand = stage_cost + gamma * interp_v(nx, nv)
                    if cand < best:
                        best = cand
                new_v[i][j] = best
        v_table = new_v

    mid = k // 2
    return v_table[mid][mid], v_table[k - 2][mid]


def simulate() -> dict:
    v_origin, v_offset = solve_2d_value_iteration(k=15)
    k_per_axis = 50
    ram_budget_cells = 125_000_000  # 1 GB of float64 (8 bytes/cell)

    dim_sweep = []
    crossover_dim = None
    for d in (2, 3, 4, 5, 6, 8, 12):
        coupled_cells = k_per_axis ** d
        decoupled_cells = max(1, d // 2) * (k_per_axis ** 2)
        fits_1gb = coupled_cells <= ram_budget_cells
        if not fits_1gb and crossover_dim is None:
            crossover_dim = d
        dim_sweep.append({
            "dim_d": d,
            "coupled_cells": coupled_cells,
            "coupled_gb": round((coupled_cells * 8) / 1e9, 4),
            "fits_1gb_ram": fits_1gb,
            "decoupled_2d_cells": decoupled_cells,
        })

    return {
        "lab_id": "lab05_curse_of_dimensionality_dynamic_programming",
        "topic": "Curse of Dimensionality in Dynamic Programming",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "exact_2d_vi_origin_cost": round(v_origin, 4),
            "exact_2d_vi_offset_cost": round(v_offset, 4),
            "k_per_axis": k_per_axis,
            "ram_wall_crossover_dim": crossover_dim,
            "dim_sweep": dim_sweep,
        },
        "takeaway": (
            f"Exact 2D Value Iteration converges cleanly (origin V={v_origin:.3f}, offset V={v_offset:.3f}), "
            f"but at k={k_per_axis} points/axis, dense grids breach the 1 GB RAM wall at d={crossover_dim} "
            f"({k_per_axis**crossover_dim:,} cells) while decoupled 2D subsystems stay under 20,000 cells."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
