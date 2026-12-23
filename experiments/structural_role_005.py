#!/usr/bin/env python3
"""OMEGA-LIGHT-STRUCTURAL-ROLE-005: location-dependent perturbation response.

A noise-generated pattern in a 1D periodic focusing DNLS lattice is perturbed
at equal-sized sets of peak, trough, boundary-gradient, or random sites.
The response is compared with an unperturbed paired trajectory.
"""
import argparse
import json
from pathlib import Path
import numpy as np


def run_case(seed=0, target="boundary", n_sites=128, coupling=1.0,
             gamma=0.25, dt=0.01, formation_time=15.0,
             post_time=15.0, phase_kick=1.0, affected_fraction=0.1):
    rng = np.random.default_rng(seed)
    state = np.ones(n_sites, dtype=np.complex128)
    state += 0.01 * (rng.normal(size=n_sites) +
                     1j * rng.normal(size=n_sites)) / np.sqrt(2.0)
    k = 2 * np.pi * np.fft.fftfreq(n_sites)
    half_linear = np.exp(-1j * (-2 * coupling * np.cos(k)) * dt / 2)

    def step(z):
        z = np.fft.ifft(np.fft.fft(z) * half_linear)
        z *= np.exp(1j * gamma * np.abs(z)**2 * dt)
        return np.fft.ifft(np.fft.fft(z) * half_linear)

    def density(z):
        p = np.abs(z)**2
        return p / p.sum()

    def participation(z):
        p = density(z)
        return float(1.0 / np.sum(p*p))

    for _ in range(round(formation_time / dt)):
        state = step(state)
    reference = state.copy()
    perturbed = state.copy()
    p = density(state)
    count = max(1, round(n_sites * affected_fraction))
    if target == "peak":
        selected = np.argsort(p)[-count:]
    elif target == "trough":
        selected = np.argsort(p)[:count]
    elif target == "boundary":
        gradient = np.abs(np.roll(p, -1) - np.roll(p, 1))
        selected = np.argsort(gradient)[-count:]
    elif target == "random":
        selected = rng.choice(n_sites, size=count, replace=False)
    else:
        raise ValueError("target must be peak, trough, boundary, or random")

    # Equal phase-only intervention: same number of sites and same phase kick.
    perturbed[selected] *= np.exp(1j * phase_kick)
    initial_corr = float(np.corrcoef(density(perturbed),
                                     density(reference))[0, 1])
    norm_after_kick = float(np.sum(np.abs(perturbed)**2))
    for _ in range(round(post_time / dt)):
        reference = step(reference)
        perturbed = step(perturbed)
    norm_final = float(np.sum(np.abs(perturbed)**2))
    return {
        "seed": seed, "target": target, "selected_sites": selected.tolist(),
        "formation_pr": participation(state),
        "final_pr": participation(perturbed),
        "reference_final_pr": participation(reference),
        "initial_density_correlation": initial_corr,
        "final_density_correlation": float(np.corrcoef(
            density(perturbed), density(reference))[0, 1]),
        "post_kick_norm_relative_drift": abs(norm_final - norm_after_kick)
            / norm_after_kick
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="structural_role_005_results.json")
    args = parser.parse_args()
    targets = ["peak", "trough", "boundary", "random"]
    nonlinear = [run_case(seed=s, target=t) for t in targets for s in range(8)]
    linear = [run_case(seed=s, target=t, gamma=0.0)
              for t in targets for s in range(8)]
    sensitivity = [
        {"dt": dt, "target": t,
         "mean_final_density_correlation": float(np.mean([
             run_case(seed=s, target=t, dt=dt)["final_density_correlation"]
             for s in range(4)]))}
        for dt in (0.02, 0.01, 0.005) for t in targets
    ]
    result = {
        "experiment": "OMEGA-LIGHT-STRUCTURAL-ROLE-005",
        "model": "1D periodic focusing DNLS, Strang split-step Fourier",
        "parameters": {"n_sites": 128, "coupling": 1.0, "gamma": 0.25,
          "dt": 0.01, "formation_time": 15.0, "post_time": 15.0,
          "phase_kick_radians": 1.0, "affected_fraction": 0.1,
          "seeds": list(range(8)), "targets": targets},
        "nonlinear_runs": nonlinear, "linear_negative_controls": linear,
        "time_step_sensitivity": sensitivity,
        "notes": ["Phase-only kick preserves norm at intervention.",
          "Correlation compares normalized intensity distributions.",
          "Trough and peak selection is based on pre-kick intensity.",
          "Boundary selection uses the largest centered local intensity gradients."]
    }
    Path(args.output).write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(f"Saved {args.output}: {len(nonlinear)} nonlinear and {len(linear)} controls")


if __name__ == "__main__":
    main()
