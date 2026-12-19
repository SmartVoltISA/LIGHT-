import numpy as np
from experiments.light_structure_005 import CHIRPS, pulse, apply_pulse, measure, DIM

def ground():
    x=np.zeros(DIM,dtype=complex); x[0]=1
    return x

def test_spectral_magnitude_and_fluence_match():
    fields=[pulse(c) for c in CHIRPS]
    mags=[np.abs(x[1]) for x in fields]
    for m in mags[1:]: np.testing.assert_allclose(m,mags[0],rtol=1e-12,atol=1e-12)
    fluences=[np.sum(np.abs(x[0])**2)*0.02 for x in fields]
    assert max(fluences)-min(fluences)<1e-10

def test_phase_changes_collective_correlations():
    vals=[]
    for c in CHIRPS:
        psi,_=apply_pulse(ground(),c)
        vals.append(measure(psi)["half_chain_entropy_bits"])
    assert max(vals)-min(vals)>0.5

def test_state_norm_is_conserved():
    for c in CHIRPS:
        psi,_=apply_pulse(ground(),c)
        assert abs(np.vdot(psi,psi).real-1)<1e-8

def test_noninteracting_control_has_no_collective_entanglement():
    psi,_=apply_pulse(ground(),6.0,interactions=False)
    m=measure(psi)
    assert m["half_chain_entropy_bits"]<1e-7
    assert m["corr_l1"]<1e-7
