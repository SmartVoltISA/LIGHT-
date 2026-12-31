#!/usr/bin/env python3
"""Ω-MULTIBOUNDARY-003: noise sensitivity and smoothing controls.
Synthetic level-set model. Standard library only; not a physical optical test.
"""
from __future__ import annotations
import json, math, random, statistics

X_MIN, X_MAX = -6.0, 10.0
N, THRESHOLD = 2001, 0.4
NOISE_AMPLITUDES = (0.0, 0.002, 0.005, 0.01, 0.02, 0.05)
SEEDS = tuple(range(20))
SMOOTH_WINDOW = 9


def base_field(x: float) -> float:
    return math.exp(-((x + 1.0) / 1.0) ** 2) + 0.8 * math.exp(-((x - 2.0) / 1.0) ** 2)


def moving_average(values: list[float], window: int) -> list[float]:
    if window < 1 or window % 2 == 0:
        raise ValueError("window must be a positive odd integer")
    half, out = window // 2, []
    for i in range(len(values)):
        lo, hi = max(0, i-half), min(len(values), i+half+1)
        out.append(sum(values[lo:hi]) / (hi-lo))
    return out


def boundary_positions(noise_amplitude: float, seed: int, smooth: bool) -> list[float]:
    dx = (X_MAX-X_MIN)/(N-1)
    xs = [X_MIN+i*dx for i in range(N)]
    rng = random.Random(seed)
    ys = [base_field(x)+rng.gauss(0.0,noise_amplitude)-THRESHOLD for x in xs]
    if smooth:
        ys = moving_average(ys,SMOOTH_WINDOW)
    positions = []
    for i in range(N-1):
        if ys[i] == 0.0:
            positions.append(xs[i])
        elif ys[i]*ys[i+1] < 0.0:
            positions.append(xs[i]-ys[i]*dx/(ys[i+1]-ys[i]))
    return positions


def summarize(counts: list[int]) -> dict:
    return {"min":min(counts),"median":statistics.median(counts),
            "max":max(counts),"mean":statistics.mean(counts)}


def main() -> None:
    rows=[]
    for amplitude in NOISE_AMPLITUDES:
        raw=[len(boundary_positions(amplitude,seed,False)) for seed in SEEDS]
        smooth=[len(boundary_positions(amplitude,seed,True)) for seed in SEEDS]
        rows.append({"noise_sigma":amplitude,"raw_boundary_count":summarize(raw),
                     "smoothed_boundary_count":summarize(smooth)})
    assert rows[0]["raw_boundary_count"]["min"] == 4
    assert rows[0]["smoothed_boundary_count"]["min"] == 4
    at_001=next(row for row in rows if row["noise_sigma"] == 0.01)
    assert at_001["raw_boundary_count"]["min"] > 4
    assert at_001["smoothed_boundary_count"]["min"] == 4
    result={
      "experiment":"Ω-MULTIBOUNDARY-003",
      "status":"synthetic_noise_sensitivity_model_check_not_physical_experiment",
      "field":"two Gaussian profiles, t=2, threshold=0.4",
      "grid_points":N,"seeds":list(SEEDS),
      "noise":"independent zero-mean Gaussian perturbation at each grid sample",
      "smoothing":{"method":"centred moving average","window_points":SMOOTH_WINDOW},
      "rows":rows,
      "checks":{"zero_noise_raw_count_is_four":True,
        "zero_noise_smoothed_count_is_four":True,
        "raw_noise_creates_extra_crossings_at_sigma_0_01":True,
        "smoothing_recovers_four_crossings_at_sigma_0_01":True}
    }
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__ == "__main__":
    main()
