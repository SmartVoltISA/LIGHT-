import unittest
from edge_robustness_007 import run_case
class TestEdgeRobustness007(unittest.TestCase):
 def test_reproducible(self):
  a=run_case(seed=2); b=run_case(seed=2)
  self.assertAlmostEqual(a["recovered_density_correlation"],b["recovered_density_correlation"],places=12)
 def test_edges_removed(self):
  self.assertGreater(run_case(target="boundary_edge")["cut_edge_count"],0)
 def test_norm(self):
  self.assertLess(run_case(seed=1,fraction=.16)["recovery_norm_relative_drift"],1e-7)
 def test_invalid_target(self):
  with self.assertRaises(ValueError): run_case(target="invalid")
if __name__=="__main__": unittest.main()
