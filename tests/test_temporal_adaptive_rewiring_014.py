import unittest
import numpy as np
import temporal_adaptive_rewiring_014 as exp

class Experiment014Tests(unittest.TestCase):
    def test_lattice_regular_degree_four(self):
        d=np.bincount([v for e in exp.BASE_EDGES for v in e],minlength=exp.N)
        self.assertEqual(len(exp.BASE_EDGES),128)
        self.assertTrue(np.all(d==4))
    def test_swap_preserves_degree(self):
        proposal=exp.try_swap(exp.BASE_EDGES,exp.BASE_EDGES[0],exp.BASE_EDGES[10],0)
        if proposal is not None:
            before=np.bincount([v for e in exp.BASE_EDGES for v in e],minlength=exp.N)
            after=np.bincount([v for e in proposal for v in e],minlength=exp.N)
            self.assertTrue(np.array_equal(before,after))
            self.assertEqual(len(proposal),128)
    def test_temporal_matrix_finite(self):
        r=exp.temporal_correlation(np.random.default_rng(7).normal(size=(60,exp.N)))
        self.assertEqual(r.shape,(exp.N,exp.N))
        self.assertTrue(np.all(np.isfinite(r)))
        self.assertLessEqual(float(np.max(np.abs(r))),1+1e-12)
    def test_fixed_deterministic(self):
        a,ea,na=exp.run_condition(3,"fixed")
        b,eb,nb=exp.run_condition(3,"fixed")
        self.assertTrue(np.allclose(a,b))
        self.assertEqual(ea,eb)
        self.assertEqual((na,nb),(0,0))
if __name__=="__main__": unittest.main()
