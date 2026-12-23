"""Integrity tests for Ω-LIGHT-015 model primitives."""
import unittest, numpy as np
import experiments.mechanism_screen_015 as m

class MechanismScreen015Tests(unittest.TestCase):
    def test_base_graph(self):
        e=m.base_edges()
        self.assertEqual(len(e),128)
        self.assertTrue(np.all(np.bincount(np.asarray(e).ravel(),minlength=64)==4))
    def test_swap_preserves_degree(self):
        rng=np.random.default_rng(42); e=m.base_edges()
        accepted=0
        for _ in range(1000):
            item=m.propose_swap(e,rng)
            if item is not None:
                e,_=item; accepted+=1
                break
        self.assertEqual(accepted,1)
        self.assertEqual(len(e),128)
        self.assertTrue(np.all(np.bincount(np.asarray(e).ravel(),minlength=64)==4))
    def test_integrator_norm_small_drift(self):
        z=m.initial(0); e=m.base_edges()
        z2,_=m.evolve(z,e,100)
        rel=abs(np.vdot(z2,z2).real-np.vdot(z,z).real)/np.vdot(z,z).real
        self.assertLess(rel,1e-6)
    def test_modes_run_and_preserve_graph(self):
        for mode in ("fixed","random","instant","temporal_I","phase_rate","phase_lock","combined","anti"):
            z,e=m.run(0,mode,swaps=2,candidates=10,steps_per_swap=2)
            self.assertEqual(len(e),128)
            self.assertTrue(np.all(np.bincount(np.asarray(e).ravel(),minlength=64)==4))
            self.assertEqual(z.shape,(64,))

if __name__=="__main__": unittest.main()
