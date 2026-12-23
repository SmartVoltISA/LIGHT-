"""Ω-LIGHT-008: topology rewiring and state recovery on a 2D periodic DNLS lattice."""
import itertools, json
import numpy as np
SIDE,N=8,64
GAMMA,COUPLING,DT=.25,1.,.01
FORM,DAMAGE,RECOVERY=800,400,400
SEEDS=range(8)
def base_graph():
 e=set()
 for x in range(SIDE):
  for y in range(SIDE):
   u=x*SIDE+y
   e.add(tuple(sorted((u,((x+1)%SIDE)*SIDE+y))))
   e.add(tuple(sorted((u,x*SIDE+(y+1)%SIDE))))
 return sorted(e)
def degrees(edges):
 d=np.zeros(N,dtype=int)
 for u,v in edges: d[u]+=1; d[v]+=1
 return d
def adjacency(edges):
 a=np.zeros((N,N))
 for u,v in edges: a[u,v]=a[v,u]=1.
 return a
def rhs(z,a): return 1j*(COUPLING*(a@z)+GAMMA*np.abs(z)**2*z)
def evolve(z,a,steps):
 z=z.copy()
 for _ in range(steps):
  k1=rhs(z,a); k2=rhs(z+DT*k1/2,a); k3=rhs(z+DT*k2/2,a); k4=rhs(z+DT*k3,a)
  z+=DT*(k1+2*k2+2*k3+k4)/6
 return z
def degree_preserving_rewire(edges,rng,attempts=1200):
 cur=list(edges); es=set(cur); accepted=0
 for _ in range(attempts):
  i,j=rng.choice(len(cur),2,replace=False); a,b=cur[i]; c,d=cur[j]
  if len({a,b,c,d})!=4: continue
  if rng.random()<.5: e1,e2=tuple(sorted((a,d))),tuple(sorted((c,b)))
  else: e1,e2=tuple(sorted((a,c))),tuple(sorted((b,d)))
  if e1==e2 or e1 in es or e2 in es: continue
  es.remove(cur[i]); es.remove(cur[j]); es.update((e1,e2)); cur[i],cur[j]=e1,e2; accepted+=1
 return sorted(cur),accepted
def equal_edge_random_rewire(rng,count):
 pairs=list(itertools.combinations(range(N),2))
 return sorted(pairs[int(i)] for i in rng.choice(len(pairs),count,replace=False))
def corr(x,y):
 x=np.asarray(x).ravel(); y=np.asarray(y).ravel()
 if np.std(x)==0 or np.std(y)==0: return 1.
 return float(np.corrcoef(x,y)[0,1])
def pr(z):
 p=np.abs(z)**2
 return float(p.sum()**2/(p@p))
def lambda2(edges):
 a=adjacency(edges); L=np.diag(a.sum(1))-a
 return float(max(0.,np.linalg.eigvalsh(L)[1]))
def run():
 original=base_graph(); a0=adjacency(original); d0=degrees(original); rows=[]
 for seed in SEEDS:
  rng=np.random.default_rng(1000+seed)
  z=np.ones(N,dtype=complex)+.01*(rng.normal(size=N)+1j*rng.normal(size=N))
  formed=evolve(z,a0,FORM); ref=evolve(formed,a0,DAMAGE+RECOVERY)
  rewired,swaps=degree_preserving_rewire(original,rng)
  cases={"sham_intact":(original,0),"degree_preserving_rewire":(rewired,swaps),
         "equal_edge_random_rewire":(equal_edge_random_rewire(rng,len(original)),None)}
  for name,(edges,swap_count) in cases.items():
   damaged=evolve(formed,adjacency(edges),DAMAGE); recovered=evolve(damaged,a0,RECOVERY)
   n0=float(np.vdot(damaged,damaged).real); n1=float(np.vdot(recovered,recovered).real); deg=degrees(edges)
   rows.append({"seed":seed,"condition":name,"density_correlation":corr(np.abs(recovered)**2,np.abs(ref)**2),
    "participation_ratio":pr(recovered),"reference_participation_ratio":pr(ref),
    "relative_norm_drift_recovery":abs(n1-n0)/n0,"edge_count":len(edges),
    "degree_sequence_matches_base":bool(np.array_equal(np.sort(deg),np.sort(d0))),
    "degree_l1_sorted":int(np.abs(np.sort(deg)-np.sort(d0)).sum()),
    "algebraic_connectivity_lambda2":lambda2(edges),"accepted_degree_preserving_swaps":swap_count})
 return {"experiment":"OMEGA-LIGHT-EDGE-REWIRING-RECOVERY-008",
  "model":{"type":"2D periodic nearest-neighbour DNLS toy model","side":SIDE,"nodes":N,"base_edges":len(original),
   "base_degree":4,"gamma":GAMMA,"coupling":COUPLING,"dt":DT,"formation_steps":FORM,
   "intervention_steps":DAMAGE,"restored_topology_recovery_steps":RECOVERY,"seeds":list(SEEDS)},
  "conditions":["sham_intact","degree_preserving_rewire","equal_edge_random_rewire"],"results":rows}
if __name__=="__main__": print(json.dumps(run(),indent=2))
