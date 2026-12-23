import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from structure_stability_003 import simulate_case


class StructureStability003Tests(unittest.TestCase):
    def test_norm_conservation(self):
        r = simulate_case(n_sites=64, seed=3, dt=0.01,
                          formation_time=2.0, recovery_time=2.0, samples=3)
        self.assertLess(r["norm_relative_error"], 1e-9)

    def test_linear_control_remains_near_uniform(self):
        r = simulate_case(n_sites=128, gamma=0.0, seed=0,
                          formation_time=40.0, recovery_time=10.0, samples=3)
        self.assertGreater(r["formation_pr"], 120.0)

    def test_nonlinearity_forms_pattern_from_noise(self):
        r = simulate_case(n_sites=128, gamma=0.25, seed=0,
                          formation_time=40.0, recovery_time=10.0, samples=3)
        self.assertLess(r["formation_pr"], 100.0)

    def test_phase_kick_does_not_instantly_change_intensity_metric(self):
        r = simulate_case(n_sites=128, gamma=0.25, seed=0,
                          formation_time=40.0, recovery_time=1.0, samples=2)
        first = r["trajectory"][0]
        self.assertAlmostEqual(first["pr_perturbed"], first["pr_reference"], places=10)


if __name__ == "__main__":
    unittest.main()
