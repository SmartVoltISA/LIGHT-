import unittest,numpy as np
import function_equivalence_021 as m
class Test021(unittest.TestCase):
 def test_base_graph(self):
  self.assertEqual(len(m.BASE),128)
  self.assertTrue(np.all(np.bincount(np.asarray(m.BASE).ravel(),minlength=64)==4))
 def test_real_swap_preserves_degree(self):
  q=m.mutate(1,12345)
  self.assertEqual(q[1],1)
  self.assertTrue(m.degree_preserved(q[0]))
  self.assertEqual(len(set(m.BASE)^set(q[0])),4)
 def test_score_identity(self):
  seeds=[4,5]
  refs=[m.evolve_snap(m.initial(s),m.A0) for s in seeds]
  self.assertAlmostEqual(m.graph_score(m.BASE,seeds,refs),1.0,places=12)
if __name__=='__main__':unittest.main()
