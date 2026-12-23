import unittest,numpy as np
import robustness_022 as m
class Test022(unittest.TestCase):
 def test_graph_invariants(self):
  self.assertEqual(len(m.BASE),128);self.assertEqual(len(m.ALT),128)
  for g in (m.BASE,m.ALT):self.assertTrue(np.all(np.bincount(np.asarray(g).ravel(),minlength=64)==4))
 def test_changed_edges(self):self.assertEqual(len(set(m.BASE)^set(m.ALT)),4)
 def test_norm(self):
  p=m.initial(42,0,0);q=m.evolve(p,m.A0,1.)[120]
  self.assertLess(abs(np.linalg.norm(q)-np.linalg.norm(p))/np.linalg.norm(p),1e-7)
if __name__=='__main__':unittest.main()
