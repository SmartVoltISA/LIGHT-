import importlib.util
import pathlib
import unittest
import numpy as np

SPEC=importlib.util.spec_from_file_location("light_structure_008", pathlib.Path(__file__).with_name("light_structure_008.py"))
M=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(M)

class Structure008Tests(unittest.TestCase):
    def test_initial_graph_is_empty(self):
        w=np.zeros((M.N,M.N))
        self.assertEqual(M.metrics(np.zeros(M.N),w,w)["edge_count"],0)

    def test_weight_normalization_is_symmetric_and_bounded(self):
        rng=np.random.default_rng(11)
        raw=rng.random((M.N,M.N)); raw=(raw+raw.T)/2; np.fill_diagonal(raw,0)
        w=M.normalize_weights(raw)
        self.assertTrue(np.allclose(w,w.T))
        self.assertGreaterEqual(float(w.min()),0)
        self.assertLessEqual(float(w.max()),1)
        self.assertLessEqual(float(w.sum(axis=1).max()),M.BUDGET+0.002)

    def test_components_respect_edge_threshold(self):
        w=np.zeros((M.N,M.N))
        w[0,1]=w[1,0]=0.4; w[2,3]=w[3,2]=0.3
        cs=sorted([len(c) for c in M.components(w)],reverse=True)
        self.assertEqual(cs,[2,2,1,1,1,1])

    def test_metrics_detect_hub(self):
        w=np.zeros((M.N,M.N))
        for j in range(1,M.N): w[0,j]=w[j,0]=0.5
        q=np.zeros_like(w)
        m=M.metrics(np.zeros(M.N),w,q)
        self.assertEqual(m["hub_nodes"],[0])
        self.assertEqual(m["max_degree"],M.N-1)
        self.assertGreater(m["degree_centralization"],0.99)

    def test_phase_drive_changes_derivative(self):
        y=np.concatenate([np.linspace(-1,1,M.N),np.zeros(2*M.N*M.N)])
        omega=M.OMEGA_BASE.copy()
        a=M.derivative(y,15.0,omega,0.0,False)
        b=M.derivative(y,15.0,omega,3.0,True)
        self.assertFalse(np.allclose(a[:M.N],b[:M.N]))

    def test_experiment_has_no_light_and_light_conditions(self):
        self.assertEqual(len(M.CHIRPS),4)
        self.assertIn(0.0,M.CHIRPS)
        self.assertEqual(len(M.SEEDS),5)

if __name__=="__main__": unittest.main()
