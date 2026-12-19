"""Equal-spectrum, equal-fluence spectral-phase control of a two-level system.

Dimensionless coherent-drive model. The classical field is prescribed;
the source reservoir is not dynamically included.
"""
import json
import numpy as np


def build_pulse(chirp, n=4096, dt=0.02, sigma=0.8, peak_reference=3.0):
    omega = 2.0 * np.pi * np.fft.fftfreq(n, d=dt)
    base_spectrum = np.exp(-(omega ** 2) / (2.0 * sigma ** 2))
    shaped_spectrum = base_spectrum * np.exp(1j * chirp * omega ** 2)
    pulse = np.fft.fftshift(np.fft.ifft(shaped_spectrum))
    pulse = pulse / np.sqrt(np.sum(np.abs(pulse) ** 2) * dt)

    reference = np.fft.fftshift(np.fft.ifft(base_spectrum))
    reference = reference / np.sqrt(np.sum(np.abs(reference) ** 2) * dt)
    pulse *= peak_reference / np.max(np.abs(reference))
    return pulse, shaped_spectrum, omega, dt


def evolve(chirp, detuning=0.45, n=4096, dt=0.02):
    pulse, spectrum, omega, dt = build_pulse(chirp, n=n, dt=dt)
    psi = np.array([1.0 + 0.0j, 0.0 + 0.0j])

    def derivative(state, drive):
        hamiltonian = np.array([
            [-detuning / 2.0, np.conj(drive) / 2.0],
            [drive / 2.0, detuning / 2.0],
        ], dtype=complex)
        return -1j * (hamiltonian @ state)

    for index in range(n - 1):
        drive_1 = pulse[index]
        drive_mid = (pulse[index] + pulse[index + 1]) / 2.0
        drive_4 = pulse[index + 1]
        k1 = derivative(psi, drive_1)
        k2 = derivative(psi + dt * k1 / 2.0, drive_mid)
        k3 = derivative(psi + dt * k2 / 2.0, drive_mid)
        k4 = derivative(psi + dt * k3, drive_4)
        psi = psi + dt * (k1 + 2*k2 + 2*k3 + k4) / 6.0

    return {
        "chirp": float(chirp),
        "excited_population": float(abs(psi[1]) ** 2),
        "fluence_proxy": float(np.sum(np.abs(pulse) ** 2) * dt),
        "peak_field": float(np.max(np.abs(pulse))),
        "state_norm": float(np.vdot(psi, psi).real),
        "spectral_magnitude": np.abs(spectrum).tolist(),
    }


def run_experiment():
    chirps = [0.0, 0.5, 1.0, 2.0, 4.0, 8.0]
    runs = [evolve(chirp) for chirp in chirps]
    reference = np.array(runs[0]["spectral_magnitude"])
    max_spectral_deviation = max(
        float(np.max(np.abs(np.array(run["spectral_magnitude"]) - reference)))
        for run in runs
    )
    return {
        "experiment": "OMEGA-LIGHT-INFORMATION-002",
        "model": "detuned two-level system; prescribed classical coherent drive",
        "runs": [{k: v for k, v in run.items() if k != "spectral_magnitude"}
                 for run in runs],
        "max_spectral_magnitude_deviation": max_spectral_deviation,
        "fluence_range": [
            min(run["fluence_proxy"] for run in runs),
            max(run["fluence_proxy"] for run in runs),
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run_experiment(), indent=2))
