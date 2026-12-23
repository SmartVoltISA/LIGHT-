import unittest
from structural_perturbation_threshold_006 import run_case
class Test006(unittest.TestCase):
 def test_correlation_bounds(self):
  for t in ("peak","trough","boundary","random"):
   x=run_case(t,.1,1.,0); self.assertGreaterEqual(x,-1.000001); self.assertLessEqual(x,1.000001)
 def test_seed_reproducibility(self):
  self.assertAlmostEqual(run_case("boundary",.2,1.,7),run_case("boundary",.2,1.,7),places=12)
 def test_invalid_target(self):
  with self.assertRaises(ValueError): run_case("invalid",.1,1.,0)
if __name__=="__main__": unittest.main()
