import numpy as np
from experiments.adaptive_rewiring_013 import base_edges,degree,rewire,run
def test_base_regular_torus():
    e=base_edges()
    assert len(e)==128 and np.all(degree(e)==4)
def test_each_rewire_mode_preserves_degree_and_edges():
    e=base_edges();vals=np.linspace(0,1,64)
    for mode in ("random","adaptive","anti"):
        out,n=rewire(e,np.random.default_rng(42),vals,mode,4)
        assert n==4 and len(out)==128
        assert np.array_equal(degree(e),degree(out))
def test_run_is_complete_and_controls_are_valid():
    out=run();rows=out["results"]
    assert len(rows)==32
    assert all(r["edge_count"]==128 and r["degree_sequence_preserved"] for r in rows)
    assert all(r["accepted_swaps"]==(0 if r["condition"]=="fixed" else 24) for r in rows)
    assert max(r["norm_relative_drift_from_formed"] for r in rows)<1e-6
    for seed in range(8):
        f=next(r for r in rows if r["seed"]==seed and r["condition"]=="fixed")
        assert abs(f["state_density_correlation_vs_fixed"]-1)<1e-10
