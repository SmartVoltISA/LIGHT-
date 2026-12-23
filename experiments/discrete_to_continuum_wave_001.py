#!/usr/bin/env python3
"""Ω-LIGHT discrete-to-continuum wave comparison.

A periodic 1-D nearest-neighbour lattice is evolved analytically in Fourier
space and compared with the continuum wave equation using identical initial
conditions. This is a numerical model comparison, not a physical-vacuum test.
"""
from __future__ import annotations

import json
import numpy as np

N = 4096
L = 200.0
C = 1.0
T = 20.0
WIDTHS_IN_SPACINGS = [2, 4, 8, 16, 32]


def compare(width_in_cells: int, n: int = N, length: float = L,
            speed: float = C, time: float = T) -> dict:
    """Return discrete-vs-continuum errors for one Gaussian pulse width."""
    if width_in_cells <= 0 or n < 16 or length <= 0 or speed <= 0 or time < 0:
        raise ValueError("Invalid model parameters")

    a = length / n
    x = np.arange(n) * a
    k = 2.0 * np.pi * np.fft.fftfreq(n, d=a)
    periodic_distance = np.minimum(x, length - x)
    sigma = width_in_cells * a

    initial = np.exp(-0.5 * (periodic_distance / sigma) ** 2)
    initial_hat = np.fft.fft(initial)

    # Nearest-neighbour lattice dispersion relation:
    # omega(k) = (2 c / a) |sin(k a / 2)|.
    omega_lattice = (2.0 * speed / a) * np.abs(np.sin(k * a / 2.0))
    # Continuum wave equation dispersion relation: omega(k) = c |k|.
    omega_continuum = speed * np.abs(k)

    discrete = np.fft.ifft(
        initial_hat * np.cos(omega_lattice * time)
    ).real
    continuum = np.fft.ifft(
        initial_hat * np.cos(omega_continuum * time)
    ).real

    denominator = np.linalg.norm(continuum)
    relative_l2 = np.linalg.norm(discrete - continuum) / denominator
    peak_error = abs(np.max(discrete) - np.max(continuum)) / max(
        abs(np.max(continuum)), 1e-12
    )

    return {
        "width_in_lattice_spacings": int(width_in_cells),
        "relative_l2_error_percent": float(100.0 * relative_l2),
        "peak_amplitude_error_percent": float(100.0 * peak_error),
    }


def run() -> dict:
    rows = [compare(w) for w in WIDTHS_IN_SPACINGS]
    return {
        "experiment": "OMEGA-LIGHT-DISCRETE-CONTINUUM-001",
        "model": {
            "type": "1D periodic nearest-neighbour harmonic lattice",
            "sites": N,
            "domain_length": L,
            "lattice_spacing": L / N,
            "wave_speed": C,
            "comparison_time": T,
            "initial_condition": "periodic Gaussian displacement, zero initial velocity",
            "evolution": "Fourier-space exact mode evolution for each linear model",
        },
        "results": rows,
        "interpretation": (
            "For broad initial disturbances relative to lattice spacing, "
            "the discrete lattice approaches the continuum wave-equation "
            "prediction at the tested time."
        ),
        "limitations": [
            "This is a linear toy model, not a model of fundamental matter.",
            "The continuum equation is the long-wavelength approximation "
            "of this chosen lattice model; convergence is expected by construction.",
            "No self-organization, particle formation, electromagnetic field, "
            "quantum vacuum, or gravity is simulated.",
            "Only one-dimensional periodic geometry and one Gaussian initial "
            "condition family were tested.",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
