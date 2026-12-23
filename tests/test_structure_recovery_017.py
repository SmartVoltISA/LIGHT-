"""Integrity tests for Ω-LIGHT-017."""
import unittest,numpy as np
import structure_recovery_017 as e
class Test017(unittest.TestCase):
 def test_base(self):
  self.assertEqual(len(e.BASE),128);self.assertTrue(np.all(np.bincount(np.asarray(e.BASE).ravel(),minlength=64)==4))
 def test_swap(self):
  q=e.swap(e.BASE,np.random.default_rng(5));self.assertIsNotNone(q);es=q[0]
  self.assertEqual(len(es),128);self.assertTrue(np.all(np.bincount(np.asarray(es).ravel(),minlength=64)==4))
 def test_modes(self):
  for m in e.MODES:
   z,es,zb,n=e.run(0,m,swaps=2,candidates=20)
   self.assertEqual(len(es),128);self.assertEqual(n,0 if m=="damaged" else 2);self.assertTrue(np.all(np.isfinite(z)))
if __name__=="__main__":unittest.main()
