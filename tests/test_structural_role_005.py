import unittest
from structural_role_005 import run_case


class StructuralRole005Tests(unittest.TestCase):
    def test_phase_kick_preserves_norm_during_evolution(self):
        r = run_case(seed=2, target="boundary", n_sites=64,
                     formation_time=2, post_time=2, dt=0.01)
        self.assertLess(r["post_kick_norm_relative_drift"], 1e-10)

    def test_all_target_modes_select_equal_site_count(self):
        for target in ("peak", "trough", "boundary", "random"):
            r = run_case(seed=1, target=target, n_sites=64,
                         formation_time=1, post_time=1, dt=0.01)
            self.assertEqual(len(r["selected_sites"]), 6)

    def test_invalid_target_rejected(self):
        with self.assertRaises(ValueError):
            run_case(target="unknown", formation_time=0, post_time=0)

    def test_linear_control_is_distinct_from_nonlinear_pattern(self):
        linear = run_case(seed=0, target="boundary", gamma=0.0)
        nonlinear = run_case(seed=0, target="boundary", gamma=0.25)
        self.assertGreater(linear["formation_pr"], nonlinear["formation_pr"])


if __name__ == "__main__":
    unittest.main()
