import numpy as np
from experiments.light_structure_007 import N, BUDGET, run_one

def test_starts_without_edges_and_forms_relations():
    r=run_one(0,3.0)
    assert r["snapshots"][0]["edge_count"]==0
    assert r["snapshots"][-1]["edge_count"]>0

def test_group_memory_is_created_and_bounded():
    q=np.asarray(run_one(0,3.0)["final_group_memory"])
    assert q.max()>0 and q.min()>=0 and q.max()<=1
    np.testing.assert_allclose(q,q.T,atol=1e-8)

def test_hierarchical_feedback_differs_from_flat_learning():
    h=run_one(0,3.0,True,True,True); f=run_one(0,3.0,True,False,True)
    assert not np.allclose(h["final_weights"],f["final_weights"],atol=1e-5)

def test_fixed_control_has_no_edges_or_group_memory():
    r=run_one(0,3.0,False,False,True)
    assert all(s["edge_count"]==0 for s in r["snapshots"])
    assert np.max(np.asarray(r["final_group_memory"]))==0

def test_weights_respect_symmetry_and_node_budget():
    r=run_one(2,6.0); w=np.asarray(r["final_weights"])
    np.testing.assert_allclose(w,w.T,atol=1e-10)
    assert w.min()>=0 and w.max()<=1
    assert np.max(w.sum(axis=1))<=BUDGET+1e-8

def test_initial_conditions_change_emergent_topology():
    a=run_one(0,3.0)["snapshots"][-1]["components"]
    b=run_one(1,3.0)["snapshots"][-1]["components"]
    assert a!=b
