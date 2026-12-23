"""Invariant tests for Ω-LIGHT-019."""
import unittest, numpy as np
import causal_edge_utility_019 as m
class Test019(unittest.TestCase):
 def test_base_graph(self):
  self.assertEqual(len(m.BASE),128)
  self.assertTrue(np.all(np.bincount(np.asarray(m.BASE).ravel(),minlength=64)==4))
 def test_norm_and_ablation(self):
  z=m.evolve(m.initial(0),m.adjacency(m.BASE),300)
  r=m.trial(z,0,10)
  self.assertTrue(np.isfinite(r["causal_damage"]))
  self.assertLess(r["norm_drift"],1e-6)
 def test_groups_disjoint(self):
  z=m.evolve(m.initial(1),m.adjacency(m.BASE),300)
  g=m.select(1,m.edge_scores(z))
  self.assertFalse(set(g["high_predictive"])&set(g["low_predictive"]))
 def test_deterministic(self):
  z=m.evolve(m.initial(2),m.adjacency(m.BASE),300)
  self.assertTrue(all(np.array_equal(m.select(2,m.edge_scores(z))[k],m.select(2,m.edge_scores(z))[k]) for k in m.select(2,m.edge_scores(z))))
if __name__=="__main__":unittest.main()
