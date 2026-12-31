#!/usr/bin/env python3
"""Ω-BOUNDARY-001: reproducible analytical checks (standard library only).

This is a mathematical model check, not a physical experiment.
Run: python experiments/omega_boundary_001.py
"""
from __future__ import annotations

import json
import math

C = 299_792_458.0  # m/s


def geometric_boundary(L_m: float, omega_rad_s: float, theta_rad: float) -> dict:
    if L_m <= 0 or omega_rad_s < 0:
        raise ValueError("L must be positive and omega non-negative")
    cos_theta = math.cos(theta_rad)
    if abs(cos_theta) < 1e-12:
        raise ValueError("The tangent projection diverges at |theta| = pi/2")
    speed = L_m * omega_rad_s / (cos_theta ** 2)
    return {
        "L_m": L_m,
        "omega_rad_s": omega_rad_s,
        "theta_rad": theta_rad,
        "boundary_speed_m_s": speed,
        "boundary_speed_over_c": speed / C,
        "superluminal_geometric_rate": speed > C,
        "photon_local_speed_m_s": C,
    }


def independent_fields_boundary(
    t_s: float, v_a_m_s: float, v_b_m_s: float, offset_m: float
) -> dict:
    # A(x,t) = x - v_a*t; B(x,t) = -x + v_b*t + offset.
    # A=B => x_boundary = ((v_a+v_b)*t + offset)/2.
    x = ((v_a_m_s + v_b_m_s) * t_s + offset_m) / 2.0
    speed = (v_a_m_s + v_b_m_s) / 2.0
    return {
        "time_s": t_s,
        "v_a_m_s": v_a_m_s,
        "v_b_m_s": v_b_m_s,
        "offset_m": offset_m,
        "boundary_position_m": x,
        "boundary_speed_m_s": speed,
        "direct_coupling_term": 0.0,
    }


def main() -> None:
    geometry_cases = [
        geometric_boundary(1_000_000.0, 1.0, 0.0),
        geometric_boundary(100_000_000.0, 10.0, 0.0),
        geometric_boundary(1_000_000.0, 1.0, math.radians(30.0)),
        geometric_boundary(1_000_000.0, 1.0, math.radians(60.0)),
    ]
    independent_case = independent_fields_boundary(
        t_s=10.0, v_a_m_s=2.0, v_b_m_s=4.0, offset_m=-6.0
    )
    stationary_control = independent_fields_boundary(
        t_s=10.0, v_a_m_s=0.0, v_b_m_s=0.0, offset_m=-6.0
    )
    assert math.isclose(independent_case["boundary_speed_m_s"], 3.0)
    assert math.isclose(stationary_control["boundary_speed_m_s"], 0.0)
    assert all(case["photon_local_speed_m_s"] == C for case in geometry_cases)

    output = {
        "experiment": "Ω-BOUNDARY-001",
        "status": "analytical_model_check_not_physical_experiment",
        "c_m_s": C,
        "geometry_cases": geometry_cases,
        "independent_fields_case": independent_case,
        "stationary_control": stationary_control,
        "interpretation": [
            "A geometric intersection rate can exceed c.",
            "This rate is not the local photon speed or a superluminal information channel.",
            "An equality boundary can move when independently prescribed fields evolve.",
            "The independent-fields result does not establish causeless physical motion.",
        ],
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
