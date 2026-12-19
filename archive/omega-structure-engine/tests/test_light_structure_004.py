import numpy as np
from experiments.light_structure_004 import CHIRPS,evolve,pulse,run_experiment

def test_spectral_magnitude_is_identical():
    _,s0=pulse(CHIRPS[0])
    for c in CHIRPS[1:]:
        _,s=pulse(c)
        np.testing.assert_allclose(np.abs(s),np.abs(s0),rtol=1e-12,atol=1e-12)

def test_fluence_is_equal():
    values=[evolve(c)["fluence"] for c in CHIRPS]
    assert max(values)-min(values)<1e-10

def test_phase_changes_many_body_structure():
    values=[evolve(c)["entanglement_entropy_site0_vs_sites12_bits"] for c in CHIRPS]
    assert max(values)-min(values)>0.5

def test_state_norm_is_conserved():
    for c in CHIRPS: assert abs(evolve(c)["state_norm"]-1.0)<1e-8

def test_noninteracting_control_has_no_entanglement_or_connected_correlations():
    for c in (0.0,1.0,4.0):
        r=evolve(c,include_interactions=False)
        assert r["entanglement_entropy_site0_vs_sites12_bits"]<1e-7
        assert max(abs(x) for x in r["connected_number_correlations"])<1e-7

def test_run_reports_equal_spectral_magnitude_and_fluence():
    r=run_experiment()
    assert r["max_spectral_magnitude_deviation"]<1e-12
    assert r["fluence_max"]-r["fluence_min"]<1e-10
