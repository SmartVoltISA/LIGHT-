"""OMEGA-LIGHT-ENERGY-CLOSURE-003: closed two-mode Jaynes-Cummings toy model."""
import json
from math import factorial
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

N = 8
D = N + 1
I = np.eye(D, dtype=complex)
a = np.diag(np.sqrt(np.arange(1, D)), 1).astype(complex)
adag = a.conj().T
number = adag @ a
atom_excited = np.diag([1.0, 0.0]).astype(complex)
sigma_z = np.diag([1.0, -1.0]).astype(complex)
sigma_plus = np.array([[0, 1], [0, 0]], dtype=complex)
sigma_minus = sigma_plus.conj().T

WA, W1, W2 = 1.15, 1.0, 1.3
G1, G2 = 0.08, 0.08
TIMES = np.linspace(0.0, 100.0, 2001)
PHASES = [0.0, np.pi / 2, np.pi, 3 * np.pi / 2]


def k3(x, y, z):
    return np.kron(np.kron(x, y), z)


def build_hamiltonian(g1=G1, g2=G2):
    h_atom = (WA / 2) * k3(sigma_z, I, I)
    h_field = W1 * k3(np.eye(2), number, I) + W2 * k3(np.eye(2), I, number)
    h_int = g1 * (k3(sigma_plus, a, I) + k3(sigma_minus, adag, I))
    h_int += g2 * (k3(sigma_plus, I, a) + k3(sigma_minus, I, adag))
    return h_atom + h_field + h_int, h_atom, h_field, h_int


def coherent(alpha):
    v = np.array([alpha**k / np.sqrt(factorial(k)) for k in range(D)], dtype=complex)
    v *= np.exp(-abs(alpha)**2 / 2)
    return v / np.linalg.norm(v)


def initial_state(phi):
    ground = np.array([0.0, 1.0], dtype=complex)
    r = np.sqrt(0.8)
    return np.kron(np.kron(ground, coherent(r)), coherent(r * np.exp(1j * phi)))


def evolve(evals, evecs, psi0, t):
    coeff = evecs.conj().T @ psi0
    return evecs @ (np.exp(-1j * evals * t) * coeff)


def expectation(psi, operator):
    return float(np.real(np.vdot(psi, operator @ psi)))


def run():
    h, ha, hf, hi = build_hamiltonian()
    evals, evecs = eigh(h)
    pe_op = k3(atom_excited, I, I)
    results = []
    max_energy_drift = 0.0
    for phi in PHASES:
        psi0 = initial_state(phi)
        e0 = expectation(psi0, h)
        p_values = []
        for t in TIMES:
            psi = evolve(evals, evecs, psi0, t)
            p_values.append(expectation(psi, pe_op))
            max_energy_drift = max(max_energy_drift, abs(expectation(psi, h) - e0))
        idx = int(np.argmax(p_values))
        t_report = 12.0
        psi12 = evolve(evals, evecs, psi0, t_report)
        results.append({
            "phase_rad": float(phi),
            "max_excitation_probability": float(p_values[idx]),
            "time_of_max": float(TIMES[idx]),
            "excitation_probability_t12": expectation(psi12, pe_op),
            "matter_energy_change_t12": expectation(psi12, ha) - expectation(psi0, ha),
            "field_energy_change_t12": expectation(psi12, hf) - expectation(psi0, hf),
            "interaction_energy_t12": expectation(psi12, hi),
            "initial_total_energy": e0,
            "total_energy_t12": expectation(psi12, h),
        })
    return {
        "experiment": "OMEGA-LIGHT-ENERGY-CLOSURE-003",
        "parameters": {"N_per_mode": N, "omega_atom": WA, "omega_1": W1, "omega_2": W2, "g1": G1, "g2": G2, "alpha_abs_each": float(np.sqrt(0.8))},
        "phase_results": results,
        "max_total_energy_drift": max_energy_drift,
        "phase_response_range_t12": max(x["excitation_probability_t12"] for x in results) - min(x["excitation_probability_t12"] for x in results),
        "interpretation": "Phase-sensitive material response with equal initial energy; matter gain is balanced by field-energy loss in this closed toy model."
    }


if __name__ == "__main__":
    output = run()
    path = Path("experiments/light_energy_closure_003_results.json")
    path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output, indent=2))
