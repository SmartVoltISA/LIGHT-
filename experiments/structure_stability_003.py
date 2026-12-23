#!/usr/bin/env python3
"""OMEGA-LIGHT-STRUCTURE-STABILITY-003.

Noise-induced pattern formation, one local phase-only perturbation, then
unforced evolution. 1D periodic focusing DNLS, Strang split-step Fourier.
This is a toy-model experiment, not a physical-vacuum model.
"""
import argparse
import json
from pathlib import Path
import numpy as np


def simulate_case(n_sites=256, coupling=1.0, gamma=0.25, seed=0,
                 dt=0.005, formation_time=40.0, recovery_time=40.0,
                 phase_kick=1.0, kick_fraction=0.1, samples=21):
    rng = np.random.default_rng(seed)
    psi = np.ones(n_sites, dtype=np.complex128)
    psi += 0.01 * (rng.normal(size=n_sites) +
                  1j * rng.normal(size=n_sites)) / np.sqrt(2.0)
    k = 2.0 * np.pi * np.fft.fftfreq(n_sites)
    eigenvalues = -2.0 * coupling * np.cos(k)
    linear_half = np.exp(-1j * eigenvalues * dt / 2.0)

    def step(state):
        state = np.fft.ifft(np.fft.fft(state) * linear_half)
        state *= np.exp(1j * gamma * np.abs(state) ** 2 * dt)
        return np.fft.ifft(np.fft.fft(state) * linear_half)

    def pr(state):
        density = np.abs(state) ** 2
        return float(density.sum() ** 2 / np.sum(density ** 2))

    def rho(state):
        density = np.abs(state) ** 2
        return density / density.sum()

    for _ in range(round(formation_time / dt)):
        psi = step(psi)
    formed = psi.copy()
    perturbed = formed.copy()
    width = max(1, round(n_sites * kick_fraction))
    indices = (np.arange(width) - width // 2) % n_sites
    # Phase-only intervention: it does not instantaneously change intensity.
    perturbed[indices] *= np.exp(1j * phase_kick)
    reference = formed.copy()

    recovery_steps = round(recovery_time / dt)
    sample_steps = set(np.unique(
        np.linspace(0, recovery_steps, samples, dtype=int)).tolist())
    trajectory = []
    for i in range(recovery_steps + 1):
        if i in sample_steps:
            a, b = rho(reference), rho(perturbed)
            corr = float(np.corrcoef(a, b)[0, 1])
            trajectory.append({
                "time": i * dt,
                "pr_perturbed": pr(perturbed),
                "pr_reference": pr(reference),
                "density_correlation": corr,
            })
        if i < recovery_steps:
            reference = step(reference)
            perturbed = step(perturbed)

    norm0 = float(np.sum(np.abs(formed) ** 2))
    norm1 = float(np.sum(np.abs(perturbed) ** 2))
    return {
        "n_sites": n_sites, "coupling": coupling, "gamma": gamma,
        "seed": seed, "formation_pr": pr(formed),
        "norm_relative_error": abs(norm1 - norm0) / norm0,
        "trajectory": trajectory,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="structure_stability_003_results.json")
    parser.add_argument("--quick", action="store_true")
    args = parser.parse_args()
    sizes = [128, 256] if args.quick else [128, 256, 512]
    couplings = [0.5, 1.0] if args.quick else [0.5, 1.0, 2.0]
    seeds = [0, 1] if args.quick else [0, 1, 2]
    nonlinear, linear = [], []
    for n in sizes:
        for c in couplings:
            for seed in seeds:
                common = dict(n_sites=n, coupling=c, seed=seed,
                              dt=0.005, formation_time=40.0,
                              recovery_time=40.0)
                nonlinear.append(simulate_case(gamma=0.25, **common))
                linear.append(simulate_case(gamma=0.0, **common))
    payload = {
        "experiment": "OMEGA-LIGHT-STRUCTURE-STABILITY-003",
        "model": "1D periodic focusing DNLS; Strang split-step Fourier",
        "nonlinear_runs": nonlinear,
        "linear_negative_controls": linear,
    }
    Path(args.output).write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Wrote {args.output}: {len(nonlinear)} nonlinear and {len(linear)} controls")


if __name__ == "__main__":
    main()
