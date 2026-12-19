import unittest
import numpy as np
from experiments.light_information_equal_energy_002 import build_pulse, evolve


class EqualSpectrumPhaseControlTests(unittest.TestCase):
    def test_spectral_magnitude_is_identical(self):
        _, s0, _, _ = build_pulse(0.0)
        for chirp in (0.5, 1.0, 2.0, 4.0, 8.0):
            _, s, _, _ = build_pulse(chirp)
            np.testing.assert_allclose(np.abs(s), np.abs(s0), rtol=1e-12, atol=1e-12)

    def test_fluence_is_equal(self):
        values = [evolve(c)["fluence_proxy"] for c in (0, 0.5, 1, 2, 4, 8)]
        self.assertLess(max(values) - min(values), 1e-10)

    def test_phase_changes_material_response(self):
        values = [evolve(c)["excited_population"] for c in (0, 0.5, 1, 2, 4, 8)]
        self.assertGreater(max(values) - min(values), 0.15)

    def test_unitary_norm_is_conserved(self):
        for chirp in (0, 0.5, 1, 2, 4, 8):
            self.assertAlmostEqual(evolve(chirp)["state_norm"], 1.0, places=8)


if __name__ == "__main__":
    unittest.main()
