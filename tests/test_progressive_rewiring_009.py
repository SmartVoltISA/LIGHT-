import numpy as np
from experiments.progressive_rewiring_009 import base_edges,degrees,progressive_rewire,LEVELS,run
def test_base_four_regular_torus():
    e=base_edges();assert len(e)==128;assert np.all(degrees(e)==4)
def test_all_cumulative_swaps_preserve_degree_and_edge_count():
    base=base_edges();snaps=progressive_rewire(base,np.random.default_rng(42),LEVELS)
    for k,(e,n,_) in snaps.items():
        assert n==k and len(e)==128
        assert np.array_equal(degrees(e),degrees(base))
    assert set(snaps[128][0])!=set(base)
def test_experiment_controls_and_numerics():
    r=run()["results"]
    assert len(r)==54
    assert all(x["degree_sequence_preserved"] and x["edge_count"]==128 for x in r)
    assert all(abs(x["intensity_correlation"]-1)<1e-12 for x in r if x["swaps"]==0)
    assert max(x["relative_norm_drift"] for x in r)<1e-5
