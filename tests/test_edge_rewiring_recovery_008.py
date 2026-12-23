import numpy as np
from experiments.edge_rewiring_recovery_008 import base_graph,degrees,degree_preserving_rewire,equal_edge_random_rewire,run
def test_base_graph():
 e=base_graph(); assert len(e)==128 and np.all(degrees(e)==4)
def test_degree_preserving_rewire():
 b=base_graph(); r,n=degree_preserving_rewire(b,np.random.default_rng(7))
 assert n>0 and len(r)==128 and np.array_equal(degrees(r),degrees(b)) and set(r)!=set(b)
def test_equal_edge_count():
 e=equal_edge_random_rewire(np.random.default_rng(8),128)
 assert len(e)==128 and len(set(e))==128
def test_run_controls_and_invariants():
 r=run(); assert len(r["results"])==24
 sham=[x for x in r["results"] if x["condition"]=="sham_intact"]
 assert all(abs(x["density_correlation"]-1)<1e-12 for x in sham)
 assert all(x["edge_count"]==128 for x in r["results"])
 deg=[x for x in r["results"] if x["condition"]=="degree_preserving_rewire"]
 assert all(x["degree_sequence_matches_base"] for x in deg)
 assert max(x["relative_norm_drift_recovery"] for x in r["results"])<1e-5
