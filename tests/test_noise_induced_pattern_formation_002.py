import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from noise_induced_pattern_formation_002 import simulate


class NoisePatternFormationTests(unittest.TestCase):
    def test_linear_control_remains_nearly_uniform(self):
        result = simulate(0.0, seed=0)
        self.assertGreater(result["late_mean_effective_participation"], 240.0)

    def test_weak_focusing_nonlinarity_creates_spatial_pattern(self):
        result = simulate(0.25, seed=0)
        self.assertLess(result["late_mean_effective_participation"], 100.0)
        self.assertGreater(result["late_mean_max_site_fraction"], 0.02)

    def test_pattern_is_reproducible_across_seeds(self):
        results = [simulate(0.25, seed=s) for s in range(6)]
        prs = [r["late_mean_effective_participation"] for r in results]
        self.assertLess(max(prs) - min(prs), 20.0)

    def test_norm_is_conserved(self):
        for gamma in (0.0, 0.25, 1.0):
            self.assertLess(simulate(gamma, seed=1)["max_norm_error"], 1e-7)

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(ValueError):
            simulate(-0.1, seed=0)


if __name__ == "__main__":
    unittest.main()
