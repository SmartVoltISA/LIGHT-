#!/usr/bin/env python3
"""OMEGA-LIGHT-NOISE-STRUCTURE-002: pattern formation from weak distributed noise.

A focusing discrete nonlinear Schrodinger ring starts near a uniform background.
No localized pulse is inserted. Compare nonlinear runs with the linear control.
"""
from __future__ import annotations

import json
import numpy as np

N = 256
COUPLING = 1.0
DT = 0.005
TOTAL_TIME = 100.0
SAMPLE_EVERY = 100
GAMMAS = [0.0, 0.25, 0.5, 1.0, 2.0, 4.0, 6.0]
SEEDS = list(range(6))
NOISE_AMPLITUDE = 0.01


def simulate(gamma: float, seed: int, dt: float = DT,
             total_time: float = TOTAL_TIME) -> dict:
    if gamma < 0 or dt <= 0 or total_time <= 0:
        raise ValueError("gamma must be nonnegative and time parameters positive")
    steps = int(round(total_time / dt))
    if not np.isclose(steps * dt, total_time):
        raise ValueError("total_time must be an integer multiple of dt")

    rng = np.random.default_rng(seed)
    # Uniform background plus weak distributed complex noise; no seeded hot spot.
    psi = np.ones(N, dtype=np.complex128)
    psi += NOISE_AMPLITUDE * (
        rng.normal(size=N) + 1j * rng.normal(size=N)
    ) / np.sqrt(2.0)

    k = 2.0 * np.pi * np.fft.fftfreq(N)
    eigenvalues = -2.0 * COUPLING * np.cos(k)
    linear_phase = np.exp(-1j * eigenvalues * dt)

    initial_norm = float(np.sum(np.abs(psi) ** 2))
    prs, max_fractions, norms, energies = [], [], [], []

    for step in range(steps):
        density = np.abs(psi) ** 2
        psi *= np.exp(1j * gamma * density * dt / 2.0)
        psi = np.fft.ifft(np.fft.fft(psi) * linear_phase)
        psi *= np.exp(1j * gamma * np.abs(psi) ** 2 * dt / 2.0)

        if step % SAMPLE_EVERY == 0:
            density = np.abs(psi) ** 2
            norm = float(np.sum(density))
            prs.append(float(norm ** 2 / np.sum(density ** 2)))
            max_fractions.append(float(np.max(density) / norm))
            hopping = -2.0 * COUPLING * np.sum(
                np.conj(psi) * np.roll(psi, -1)
            ).real
            onsite = -0.5 * gamma * np.sum(density ** 2)
            norms.append(norm)
            energies.append(float(hopping + onsite))

    late = slice(len(prs) // 2, None)
    energy_scale = 2.0 * COUPLING * initial_norm + (
        gamma / 2.0 * np.sum(np.abs(psi) ** 4)
    )
    return {
        "gamma": float(gamma),
        "seed": int(seed),
        "late_mean_effective_participation": float(np.mean(prs[late])),
        "late_std_effective_participation": float(np.std(prs[late])),
        "late_mean_max_site_fraction": float(np.mean(max_fractions[late])),
        "max_norm_error": float(np.max(np.abs(np.asarray(norms) - initial_norm))),
        "normalized_energy_drift": float(
            (max(energies) - min(energies)) / (energy_scale + 1e-12)
        ),
    }


def run() -> dict:
    rows = [simulate(g, seed) for g in GAMMAS for seed in SEEDS]
    summary = []
    for gamma in GAMMAS:
        group = [r for r in rows if r["gamma"] == gamma]
        pr = np.asarray([r["late_mean_effective_participation"] for r in group])
        peak = np.asarray([r["late_mean_max_site_fraction"] for r in group])
        summary.append({
            "gamma": gamma,
            "seeds": len(group),
            "late_mean_effective_participation": float(np.mean(pr)),
            "late_std_across_seeds": float(np.std(pr, ddof=1)),
            "late_mean_max_site_fraction": float(np.mean(peak)),
            "max_norm_error": max(r["max_norm_error"] for r in group),
            "max_normalized_energy_drift": max(r["normalized_energy_drift"] for r in group),
        })

    return {
        "experiment": "OMEGA-LIGHT-NOISE-STRUCTURE-002",
        "model": "1D periodic focusing discrete nonlinear Schrodinger ring",
        "parameters": {
            "sites": N,
            "coupling": COUPLING,
            "dt": DT,
            "total_time": TOTAL_TIME,
            "gamma_values": GAMMAS,
            "seeds": SEEDS,
            "initial_condition": "uniform complex background plus 1% distributed complex Gaussian noise",
            "localized_initial_pulse": False,
            "integrator": "Strang split-step Fourier",
        },
        "metric": "effective participation = (sum |psi|^2)^2 / sum |psi|^4; lower means more concentrated spatial distribution",
        "summary": summary,
        "per_seed": rows,
        "limitations": [
            "The focusing nonlinearity is explicitly included in the equation.",
            "The system begins near a uniform finite-amplitude background, not from a zero-energy vacuum.",
            "The result is pattern formation in a mathematical DNLS model, not evidence about physical light or vacuum.",
            "The observed pattern is not by itself proof of long-term stable solitons.",
            "Only one dimension, one lattice size, one noise level, and a finite parameter scan were tested.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
