import unittest
from perturbation_response_004 import run_case
class TestPerturbationResponse004(unittest.TestCase):
 def test_global_phase_is_density_invariant(self):
  r=run_case(perturbation="global_phase",strength=1.,seed=2)
  self.assertAlmostEqual(r["final_density_correlation"],1.,places=10)
 def test_linear_control_does_not_form_pattern(self):
  self.assertGreater(run_case(gamma=0.,seed=0)["formation_pr"],120.)
 def test_nonlinearity_forms_pattern(self):
  self.assertLess(run_case(gamma=.25,seed=0)["formation_pr"],100.)
 def test_norm_conserved_after_intervention(self):
  for k,s in [("local_phase",1.),("local_amplitude",.5),("distributed_noise",.1)]:
   self.assertLess(run_case(perturbation=k,strength=s,seed=1)["post_intervention_norm_relative_drift"],1e-10)
if __name__=="__main__": unittest.main()
