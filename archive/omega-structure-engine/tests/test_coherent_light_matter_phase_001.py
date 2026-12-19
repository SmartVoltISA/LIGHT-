import unittest
import numpy as np
from experiments.coherent_light_matter_phase_001 import (
    material_response, run_phase_sweep
)


class CoherentLightMatterPhaseTests(unittest.TestCase):
    def test_state_norm_is_conserved(self):
        for result in run_phase_sweep():
            self.assertAlmostEqual(result["state_norm"], 1.0, places=12)

    def test_same_pulse_area_different_phase_changes_response(self):
        results = run_phase_sweep()
        populations = [r["excited_population"] for r in results]
        self.assertGreater(max(populations) - min(populations), 0.9)

    def test_phase_opposite_work_signs(self):
        results = run_phase_sweep()
        changes = [r["material_energy_change_dimensionless"] for r in results]
        self.assertAlmostEqual(changes[0], 0.0, places=12)
        self.assertAlmostEqual(changes[1], -0.5, places=12)
        self.assertAlmostEqual(changes[3], 0.5, places=12)


if __name__ == "__main__":
    unittest.main()
