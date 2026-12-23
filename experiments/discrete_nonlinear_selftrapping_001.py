#!/usr/bin/env python3
"""OMEGA-LIGHT-SELFTRAPPING-001: nonlinear discrete-wave localization test.

Discrete nonlinear Schrodinger (DNLS) ring. Compare linear propagation with
focusing onsite nonlinearity under identical lattice, norm, and initial pulse.
This is a mathematical toy model, not a physical model of light in vacuum.
"""
from __future__ import annotations

import json
import numpy as np

N = 256
COUPLING = 1.0
DT = 0.01
TOTAL_TIME = 200.0
SAMPLE_EVERY = 100
GAMMAS = [0.0, 2.0, 4.0, 6.0, 8.0]
SEEDS = list(range(8))
PERTURBATION = 0.01


def simulate(gamma: float, seed: int, perturbation: float = PERTURBATION,
             dt: float = DT, total_time: float = TOTAL_TIME) -> dict:
    """Evolve one normalized localized pulse with Strang splitting."""
    if gamma < 0 or perturbation < 0 or dt <= 0 or total_time <= 0:
        raise ValueError("gamma/perturbation must be nonnegative; time steps positive")

    rng = np.random.default_rng(seed)
    psi = np.zeros(N, dtype=np.complex128)
    psi[N // 2] = 1.0

    if perturbation:
        noise = rng.normal(size=N) + 1j * rng.normal(size=N)
        noise[N // 2] = 0.0
        psi += perturbation * noise / np.sqrt(2.0 * N)
        psi /= np.linalg.norm(psi)

    # Linear operator eigenvalues for periodic nearest-neighbour coupling.
    k = 2.0 * np.pi * np.fft.fftfreq(N)
    linear_eigenvalues = -2.0 * COUPLING * np.cos(k)
    linear_phase = np.exp(-1j * linear_eigenvalues * dt)

    steps = int(round(total_time / dt))
    if not np.isclose(steps * dt, total_time):
        raise ValueError("total_time must be an integer multiple of dt")

    participation, max_fraction, norms, energies = [], [], [], []

    for step in range(steps):
        density = np.abs(psi) ** 2

        # Focusing DNLS convention:
        # i dpsi_n/dt = -C(psi_(n+1)+psi_(n-1)) - gamma |psi_n|^2 psi_n.
        psi *= np.exp(1j * gamma * density * dt / 2.0)
        psi = np.fft.ifft(np.fft.fft(psi) * linear_phase)
        psi *= np.exp(1j * gamma * np.abs(psi) ** 2 * dt / 2.0)

        if step % SAMPLE_EVERY == 0:
            density = np.abs(psi) ** 2
            norm = float(np.sum(density))
            participation.append(float(1.0 / np.sum(density ** 2)))
            max_fraction.append(float(np.max(density)))
            # Hamiltonian: -C sum(psi*_n psi_(n+1)+c.c.) - gamma/2 sum(|psi|^4).
            hopping = -2.0 * COUPLING * np.sum(
                np.conj(psi) * np.roll(psi, -1)
            ).real
            onsite = -0.5 * gamma * np.sum(density ** 2)
            norms.append(norm)
            energies.append(float(hopping + onsite))

    late = slice(len(participation) // 2, None)
    energy_scale = 2.0 * COUPLING + gamma / 2.0
    return {
        "gamma": float(gamma),
        "seed": int(seed),
        "perturbation_amplitude": float(perturbation),
        "late_mean_participation_ratio": float(np.mean(participation[late])),
        "late_std_participation_ratio": float(np.std(participation[late])),
        "late_mean_max_site_fraction": float(np.mean(max_fraction[late])),
        "max_norm_error": float(np.max(np.abs(np.asarray(norms) - 1.0))),
        "normalized_energy_drift": float(
            (max(energies) - min(energies)) / (energy_scale + 1e-12)
        ),
    }


def run() -> dict:
    per_seed = [
        simulate(gamma, seed)
        for gamma in GAMMAS
        for seed in SEEDS
    ]
    summaries = []
    for gamma in GAMMAS:
        rows = [r for r in per_seed if r["gamma"] == gamma]
        prs = np.asarray([r["late_mean_participation_ratio"] for r in rows])
        max_fractions = np.asarray([r["late_mean_max_site_fraction"] for r in rows])
        summaries.append({
            "gamma": gamma,
            "seeds": len(rows),
            "late_mean_participation_ratio": float(np.mean(prs)),
            "late_std_across_seeds_participation_ratio": float(np.std(prs, ddof=1)),
            "late_mean_max_site_fraction": float(np.mean(max_fractions)),
            "max_normalized_energy_drift": max(r["normalized_energy_drift"] for r in rows),
            "max_norm_error": max(r["max_norm_error"] for r in rows),
        })

    return {
        "experiment": "OMEGA-LIGHT-SELFTRAPPING-001",
        "model": "1D periodic discrete nonlinear Schrodinger ring",
        "parameters": {
            "sites": N,
            "coupling": COUPLING,
            "time_step": DT,
            "total_time": TOTAL_TIME,
            "sample_interval_steps": SAMPLE_EVERY,
            "gamma_values": GAMMAS,
            "random_seeds": SEEDS,
            "initial_condition": "one-site unit-norm pulse plus normalized complex noise",
            "perturbation_amplitude": PERTURBATION,
            "integrator": "Strang split-step Fourier method",
        },
        "metrics": {
            "participation_ratio": "1 / sum_n(|psi_n|^4); lower means stronger localization",
            "max_site_fraction": "maximum site norm density; higher means stronger localization",
            "norm_error": "maximum absolute deviation of sum_n(|psi_n|^2) from 1",
            "energy_drift": "energy range divided by a fixed model scale",
        },
        "summary": summaries,
        "per_seed": per_seed,
        "limitations": [
            "This is a one-dimensional mathematical DNLS model, not an electromagnetic vacuum model.",
            "The nonlinearity is explicitly built into the equation; the experiment does not derive it from more primitive rules.",
            "A localized pulse is supplied as the initial condition; the experiment tests persistence/self-trapping, not spontaneous creation from a featureless state.",
            "The result does not establish that physical light self-localizes in vacuum.",
            "Only one lattice size, one coupling, one initial pulse family, and a finite gamma scan were tested.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
