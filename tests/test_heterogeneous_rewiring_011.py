import numpy as np
from experiments.heterogeneous_rewiring_011 import base_edges,degree,rewire,run
def test_torus_degree_and_edge_count():
    e=base_edges()
    assert len(e)==128 and np.all(degree(e)==4)
def test_rewiring_preserves_degree_sequence():
    e=base_edges();r,n=rewire(e,np.random.default_rng(19),8)
    assert n==8 and len(r)==128
    assert np.array_equal(degree(e),degree(r))
    assert set(e)!=set(r)
def test_run_controls_and_heterogeneity():
    out=run();rows=out["results"]
    assert len(rows)==56
    assert all(r["accepted_swaps"]==r["swaps"] for r in rows)
    assert all(r["edge_count"]==128 and r["degree_sequence_preserved"] for r in rows)
    control=[r for r in rows if r["swaps"]==0]
    assert all(abs(r["state_density_correlation"]-1)<1e-10 for r in control)
    assert all(r["pr_reference"]<63 for r in control)
    assert max(r["norm_drift"] for r in rows)<1e-6
