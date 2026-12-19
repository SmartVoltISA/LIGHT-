import numpy as np
from experiments.light_structure_006 import N, ROW_BUDGET, run_one

def test_empty_graph_becomes_connected_relational_network():
    r=run_one(0,3.)
    assert r["snapshots"][0]["edge_count"]==0
    assert r["snapshots"][-1]["edge_count"]>0

def test_fixed_graph_control_remains_empty():
    r=run_one(0,3.,adaptive=False)
    assert all(x["edge_count"]==0 for x in r["snapshots"])

def test_weights_are_symmetric_bounded_and_budgeted():
    w=np.asarray(run_one(2,6.)["final_weights"])
    np.testing.assert_allclose(w,w.T,atol=1e-12)
    assert w.min()>=0 and w.max()<=1
    assert np.max(w.sum(axis=1))<=ROW_BUDGET+1e-8

def test_components_partition_all_nodes():
    r=run_one(1,1.)
    assert sorted(v for c in r["snapshots"][-1]["components"] for v in c)==list(range(N))

def test_adaptation_can_form_links_without_light():
    r=run_one(0,0.,adaptive=True,drive_enabled=False)
    assert r["snapshots"][-1]["edge_count"]>0

def test_initial_conditions_change_final_network():
    a=run_one(0,3.)["final_weights"]; b=run_one(1,3.)["final_weights"]
    assert not np.allclose(a,b,atol=1e-4)
