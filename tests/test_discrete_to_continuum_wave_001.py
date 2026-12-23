import sys
import unittest
from pathlib import Path

# Keep the repository's experiments/ and tests/ folders independently runnable.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "experiments"))
from discrete_to_continuum_wave_001 import compare, run


class DiscreteContinuumTests(unittest.TestCase):
    def test_error_decreases_for_broader_profiles(self):
        errors = [
            compare(w)["relative_l2_error_percent"]
            for w in [2, 4, 8, 16, 32]
        ]
        self.assertTrue(all(a > b for a, b in zip(errors, errors[1:])))

    def test_broad_profile_has_small_error(self):
        self.assertLess(compare(32)["relative_l2_error_percent"], 0.1)

    def test_invalid_width_rejected(self):
        with self.assertRaises(ValueError):
            compare(0)

    def test_run_contains_limitations(self):
        result = run()
        self.assertEqual(len(result["results"]), 5)
        self.assertTrue(result["limitations"])


if __name__ == "__main__":
    unittest.main()
