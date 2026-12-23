import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from discrete_nonlinear_selftrapping_001 import simulate


class NonlinearSelfTrappingTests(unittest.TestCase):
    def test_strong_nonlinearity_localizes_relative_to_linear_control(self):
        linear = simulate(0.0, seed=0)
        nonlinear = simulate(6.0, seed=0)
        self.assertGreater(linear["late_mean_participation_ratio"], 10.0)
        self.assertLess(nonlinear["late_mean_participation_ratio"], 2.0)

    def test_localization_survives_small_seeded_perturbations(self):
        rows = [simulate(6.0, seed=s) for s in range(4)]
        mean_pr = sum(r["late_mean_participation_ratio"] for r in rows) / len(rows)
        self.assertLess(mean_pr, 2.0)
        self.assertTrue(all(r["late_mean_max_site_fraction"] > 0.8 for r in rows))

    def test_norm_is_conserved(self):
        for gamma in (0.0, 4.0, 8.0):
            self.assertLess(simulate(gamma, seed=1)["max_norm_error"], 1e-9)

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(ValueError):
            simulate(-1.0, seed=0)


if __name__ == "__main__":
    unittest.main()
