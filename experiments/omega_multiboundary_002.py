#!/usr/bin/env python3
"""Ω-MULTIBOUNDARY-002: level-set topology and grid-convergence model.

Standard library only. Synthetic scalar-field model check, not an optical
bench experiment and not a claim about fundamental physical boundaries.
Run: python experiments/omega_multiboundary_002.py
"""
from __future__ import annotations
import json
import math

X_MIN, X_MAX = -6.0, 10.0
THRESHOLDS = (0.2, 0.4, 0.6, 0.8)
TIMES = (0.0, 1.0, 2.0, 3.0, 4.0)


def field(x: float, t: float, moving: bool = True) -> float:
    """Sum of two non-interfering Gaussian intensity profiles."""
    c1 = -1.0
    c2 = 1.0 + (0.5 * t if moving else 0.0)
    return math.exp(-((x - c1) / 1.0) ** 2) + 0.8 * math.exp(-((x - c2) / 1.0) ** 2)


def roots(threshold: float, t: float, n: int = 4001, moving: bool = True) -> list[float]:
    if n < 3:
        raise ValueError("n must be >= 3")
    dx = (X_MAX - X_MIN) / (n - 1)
    xs = [X_MIN + i * dx for i in range(n)]
    ys = [field(x, t, moving) - threshold for x in xs]
    out: list[float] = []
    for i in range(n - 1):
        if ys[i] == 0.0:
            out.append(xs[i])
        elif ys[i] * ys[i + 1] < 0.0:
            out.append(xs[i] - ys[i] * dx / (ys[i + 1] - ys[i]))
    return out


def main() -> None:
    timeline = []
    for t in TIMES:
        timeline.append({
            "time": t,
            "thresholds": {
                str(q): {"boundary_count": len(roots(q, t)), "positions": roots(q, t)}
                for q in THRESHOLDS
            },
        })

    static_counts = {
        str(q): [len(roots(q, t, moving=False)) for t in TIMES]
        for q in THRESHOLDS
    }
    assert all(len(set(counts)) == 1 for counts in static_counts.values())

    dynamic_counts = [len(roots(0.4, t)) for t in TIMES]
    assert dynamic_counts[0] == 2 and dynamic_counts[-1] == 4

    reference = roots(0.4, 2.0, n=8001)
    convergence = []
    for n in (501, 1001, 2001, 4001):
        candidate = roots(0.4, 2.0, n=n)
        assert len(candidate) == len(reference)
        max_error = max(abs(a - b) for a, b in zip(candidate, reference))
        convergence.append({
            "grid_points": n,
            "root_count": len(candidate),
            "max_position_error_vs_8001": max_error,
        })
    assert convergence[-1]["max_position_error_vs_8001"] < convergence[0]["max_position_error_vs_8001"]

    result = {
        "experiment": "Ω-MULTIBOUNDARY-002",
        "status": "synthetic_scalar_field_model_check_not_physical_experiment",
        "model": "sum of two Gaussian intensity profiles; second centre moves at 0.5 coordinate_units/time_unit",
        "domain": [X_MIN, X_MAX],
        "thresholds": list(THRESHOLDS),
        "timeline": timeline,
        "dynamic_boundary_counts_q_0_4": dynamic_counts,
        "static_control_boundary_counts": static_counts,
        "grid_convergence_t2_q0_4": convergence,
        "checks": {
            "static_control_topology_constant": True,
            "dynamic_level_set_split_observed": True,
            "grid_convergence_improves": True,
        },
        "interpretation": [
            "A scalar field can have multiple level-set boundaries at one threshold.",
            "Changing field geometry can change boundary count without boundaries being material objects.",
            "Boundary count depends on the chosen threshold.",
            "This is a synthetic mathematical demonstration, not evidence that optical shadows obey this exact model.",
        ],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
