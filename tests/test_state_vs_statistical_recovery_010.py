import numpy as np
from experiments.state_vs_statistical_recovery_010 import base_edges, adj, rewire, run
def test_torus_has_128_edges_and_degree_four():
    e=base_edges();d=np.zeros(64,int)
    for a,b in e:d[a]+=1;d[b]+=1
    assert len(e)==128 and np.all(d==4)
def test_rewiring_preserves_degree_and_edge_count():
    e=base_edges();r,n=rewire(e,np.random.default_rng(3),8)
    d=lambda es: np.bincount([v for edge in es for v in edge],minlength=64)
    assert n==8 and len(r)==128 and np.array_equal(d(e),d(r)) and set(e)!=set(r)
def test_sham_and_metric_bounds():
    out=run();rows=out["results"]
    sham=[r for r in rows if r["swaps"]==0]
    assert len(rows)==56 and all(abs(r["state_density_correlation"]-1)<1e-12 for r in sham)
    assert all(r["edge_count"]==128 and r["degree_sequence_preserved"] for r in rows)
    assert all(-1<=r["state_density_correlation"]<=1 for r in rows)
