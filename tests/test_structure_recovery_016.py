"""Integrity tests for Ω-LIGHT-016."""
import numpy as np
from experiments.structure_recovery_016 import BASE,N,random_swaps,initial,evolve
def test_base_graph():
 assert len(BASE)==128 and np.all(np.bincount(np.asarray(BASE).ravel(),minlength=N)==4)
def test_degree_preserving_swaps():
 out=random_swaps(BASE,np.random.default_rng(7),12)
 assert len(out)==128 and np.array_equal(np.bincount(np.asarray(out).ravel(),minlength=N),np.full(N,4))
def test_norm_conservation_short_run():
 z=initial(0);z2=evolve(z,BASE,100)
 assert abs(np.vdot(z2,z2).real-np.vdot(z,z).real)/np.vdot(z,z).real<1e-6
