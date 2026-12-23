"""Invariant tests for relation_utility_018.py; run from experiments directory."""
import unittest, numpy as np
import relation_utility_018 as m
class Test018(unittest.TestCase):
 def test_base_graph(self):
  self.assertEqual(len(m.BASE),128)
  self.assertTrue(np.all(np.bincount(np.asarray(m.BASE).ravel(),minlength=64)==4))
 def test_memory_is_finite(self):
  _,h=m.evolve(m.init(0),m.BASE,100,True); u,c=m.learn(h[-81:])
  self.assertTrue(np.isfinite(u).all()); self.assertTrue(np.isfinite(c).all())
  self.assertTrue(np.allclose(u,u.T)); self.assertTrue(np.allclose(c,c.T))
 def test_all_modes_preserve_degree(self):
  for mode in m.MODES:
   r=m.run(0,mode)
   self.assertEqual(r["edge_count"],128); self.assertTrue(r["degree_sequence_preserved"])
   self.assertEqual(r["accepted_swaps"],0 if mode=="damaged" else 16)
 def test_deterministic(self):
  self.assertEqual(m.run(2,"utility_memory"),m.run(2,"utility_memory"))
if __name__=="__main__":unittest.main()
