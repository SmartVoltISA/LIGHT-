import unittest
from omega_spectrum.frequency_grid import logarithmic_grid, grid_from_registry_band
class GridTests(unittest.TestCase):
 def test_grid(self):
  g=logarithmic_grid(1e3,1e9,10); self.assertEqual(g[0],1e3); self.assertEqual(g[-1],1e9); self.assertTrue(all(a<b for a,b in zip(g,g[1:]))); self.assertGreaterEqual(len(g),61)
 def test_single(self): self.assertEqual(logarithmic_grid(10,10),[10.0])
 def test_invalid(self):
  for args in [(0,10),(10,1),(1,float("inf")),(1,10,0)]:
   with self.assertRaises(ValueError): logarithmic_grid(*args)
 def test_open_gamma(self):
  r={"coverage":[{"band":"gamma","frequency_min_hz":3e19,"frequency_max_hz":None}]}
  with self.assertRaises(ValueError): grid_from_registry_band(r,"gamma")
  self.assertEqual(grid_from_registry_band(r,"gamma",3e21)[-1],3e21)
if __name__=="__main__": unittest.main()
