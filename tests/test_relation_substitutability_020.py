import unittest,numpy as np
import relation_substitutability_020 as m
class Test020(unittest.TestCase):
 def test_base(self):self.assertEqual(len(m.BASE),128);self.assertTrue(np.all(np.bincount(np.asarray(m.BASE).ravel(),minlength=64)==4))
 def test_swap_degree(self):
  for e in m.BASE[1:]:
   for ori in (0,1):
    q=m.swap(m.BASE,m.BASE[0],e,ori)
    if q:
     g,_=q;self.assertEqual(len(g),128);self.assertTrue(np.all(np.bincount(np.asarray(g).ravel(),minlength=64)==4));return
  self.fail('No valid swap')
 def test_remove(self):
  u,v=m.BASE[0];g=[e for e in m.BASE if e!=(u,v)];d=np.bincount(np.asarray(g).ravel(),minlength=64);self.assertEqual(sum(d==3),2);self.assertEqual(sum(d==4),62)
if __name__=='__main__':unittest.main()