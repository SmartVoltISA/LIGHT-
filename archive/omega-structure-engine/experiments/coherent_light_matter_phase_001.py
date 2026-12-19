"""Coherent light-matter control toy model: phase vs material-state response.

This is a resonantly driven two-level system with a prescribed classical pulse.
It is not a full Maxwell-field simulation and does not model photon creation.
"""
import numpy as np

SIGMA_X = np.array([[0, 1], [1, 0]], dtype=complex)
SIGMA_Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
SIGMA_Z = np.array([[1, 0], [0, -1]], dtype=complex)
IDENTITY = np.eye(2, dtype=complex)


def pulse_unitary(area: float, phase: float) -> np.ndarray:
    drive_axis = np.cos(phase) * SIGMA_X + np.sin(phase) * SIGMA_Y
    return (np.cos(area / 2) * IDENTITY
            - 1j * np.sin(area / 2) * drive_axis)


def material_response(area: float, phase: float) -> dict:
    # Coherent initial superposition; phase is defined relative to its coherence.
    psi_initial = np.array([1, 1], dtype=complex) / np.sqrt(2)
    psi_final = pulse_unitary(area, phase) @ psi_initial

    # Dimensionless bare material Hamiltonian H0 = sigma_z / 2.
    h0 = 0.5 * SIGMA_Z
    energy_initial = float(np.vdot(psi_initial, h0 @ psi_initial).real)
    energy_final = float(np.vdot(psi_final, h0 @ psi_final).real)

    excited_population = float(abs(psi_final[1]) ** 2)
    return {
        "pulse_area_rad": float(area),
        "relative_phase_rad": float(phase),
        "excited_population": excited_population,
        "material_energy_change_dimensionless": energy_final - energy_initial,
        "state_norm": float(np.vdot(psi_final, psi_final).real),
    }


def run_phase_sweep() -> list[dict]:
    area = np.pi / 2
    phases = [0, np.pi / 2, np.pi, 3 * np.pi / 2]
    return [material_response(area, phase) for phase in phases]


if __name__ == "__main__":
    import json
    print(json.dumps(run_phase_sweep(), indent=2))
