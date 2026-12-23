import numpy as np
from experiments.state_organization_controls_012 import base_edges, adjacency, rewire, run
def test_base_graph():
 e=base_edges();d=np.zeros(64,int)
 for a,b in e:d[a]+=1;d[b]+=1
 assert len(e)==128 and np.all(d==4)
def test_rewire_preserves_degree_and_edge_count():
 e=base_edges();r,n=rewire(e,np.random.default_rng(42),8)
 d=lambda es: np.bincount(np.array(es).ravel(),minlength=64)
 assert n==8 and len(r)==128 and np.array_equal(d(e),d(r))
def test_control_conditions_and_sham():
 out=run();rows=out["results"]
 assert len(rows)==6*7*3
 assert {r["condition"] for r in rows}=={"topology_restored","spatial_shuffle_control","phase_randomized_control"}
 sham=[r for r in rows if r["swaps"]==0 and r["condition"]=="topology_restored"]
 assert len(sham)==6 and all(abs(r["state_density_correlation"]-1)<1e-10 for r in sham)
