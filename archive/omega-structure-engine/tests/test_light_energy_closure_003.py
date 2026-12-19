import numpy as np
from experiments.light_energy_closure_003 import (
    TIMES, PHASES, build_hamiltonian, initial_state, evolve, expectation,
    atom_excited, I, k3, run
)
from scipy.linalg import eigh


def test_hamiltonian_is_hermitian():
    h, *_ = build_hamiltonian()
    assert np.allclose(h, h.conj().T, atol=1e-12)


def test_phase_does_not_change_initial_total_energy():
    h, *_ = build_hamiltonian()
    energies = [expectation(initial_state(phi), h) for phi in PHASES]
    assert np.ptp(energies) < 1e-12


def test_closed_model_conserves_total_energy():
    h, *_ = build_hamiltonian()
    vals, vecs = eigh(h)
    psi0 = initial_state(np.pi / 2)
    e0 = expectation(psi0, h)
    for t in [0.0, 12.0, 50.0, 100.0]:
        assert abs(expectation(evolve(vals, vecs, psi0, t), h) - e0) < 1e-10


def test_no_coupling_control_keeps_atom_in_ground_state():
    h, *_ = build_hamiltonian(g1=0.0, g2=0.0)
    vals, vecs = eigh(h)
    pe = k3(atom_excited, I, I)
    psi0 = initial_state(np.pi / 3)
    for t in [0.0, 12.0, 50.0, 100.0]:
        assert expectation(evolve(vals, vecs, psi0, t), pe) < 1e-12


def test_phase_changes_material_response():
    result = run()
    assert result["phase_response_range_t12"] > 0.1
    assert result["max_total_energy_drift"] < 1e-10


def test_matter_gain_matches_field_loss():
    result = run()
    for row in result["phase_results"]:
        assert abs(row["matter_energy_change_t12"] + row["field_energy_change_t12"]) < 1e-10
