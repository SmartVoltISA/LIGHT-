"""Ω-LIGHT-009: progressive degree-preserving rewiring on a 2D periodic DNLS graph."""
import json
import numpy as np
SIDE=8; N=64; GAMMA=.25; COUPLING=1.; DT=.01
FORM=500; DAMAGE=300; RECOVER=300
SEEDS=range(6); LEVELS=[0,1,2,4,8,16,32,64,128]
def base_edges():
    e=set()
    for x in range(SIDE):
        for y in range(SIDE):
            u=x*SIDE+y
            for v in (((x+1)%SIDE)*SIDE+y,x*SIDE+(y+1)%SIDE):
                e.add(tuple(sorted((u,v))))
    return sorted(e)
def adjacency(edges):
    a=np.zeros((N,N))
    for u,v in edges:a[u,v]=a[v,u]=1.
    return a
def degrees(edges):
    d=np.zeros(N,int)
    for u,v in edges:d[u]+=1;d[v]+=1
    return d
def rhs(z,a):return 1j*(COUPLING*(a@z)+GAMMA*np.abs(z)**2*z)
def evolve(z,a,n):
    z=z.copy()
    for _ in range(n):
        k1=rhs(z,a);k2=rhs(z+DT*k1/2,a);k3=rhs(z+DT*k2/2,a);k4=rhs(z+DT*k3,a)
        z+=DT*(k1+2*k2+2*k3+k4)/6
    return z
def progressive_rewire(edges,rng,levels):
    cur=list(edges); es=set(cur); snaps={0:(sorted(cur),0,0)}; accepted=tries=0
    while accepted<max(levels) and tries<max(levels)*50+100:
        tries+=1;i,j=rng.choice(len(cur),2,replace=False)
        a,b=cur[i];c,d=cur[j]
        if len({a,b,c,d})<4:continue
        if rng.random()<.5:e1,e2=tuple(sorted((a,d))),tuple(sorted((c,b)))
        else:e1,e2=tuple(sorted((a,c))),tuple(sorted((b,d)))
        if e1==e2 or e1 in es or e2 in es:continue
        es.remove(cur[i]);es.remove(cur[j]);es.update((e1,e2))
        cur[i],cur[j]=e1,e2;accepted+=1
        if accepted in levels:snaps[accepted]=(sorted(cur),accepted,tries)
    if set(snaps)!=set(levels):raise RuntimeError("Unable to reach all swap levels")
    return snaps
def corr(z,w):return float(np.corrcoef(np.abs(z)**2,np.abs(w)**2)[0,1])
def pr(z):
    p=np.abs(z)**2
    return float(p.sum()**2/(p@p))
def lambda2(edges):
    a=adjacency(edges);return float(np.linalg.eigvalsh(np.diag(a.sum(1))-a)[1])
def run():
    base=base_edges();d0=degrees(base);a0=adjacency(base);out=[]
    for seed in SEEDS:
        rg=np.random.default_rng(9000+seed)
        z0=np.ones(N,dtype=complex)+.01*(rg.normal(size=N)+1j*rg.normal(size=N))
        formed=evolve(z0,a0,FORM);ref=evolve(formed,a0,DAMAGE+RECOVER)
        snaps=progressive_rewire(base,np.random.default_rng(20000+seed),LEVELS)
        for level in LEVELS:
            edges,accepted,tries=snaps[level]
            damaged=evolve(formed,adjacency(edges),DAMAGE)
            recovered=evolve(damaged,a0,RECOVER)
            nd=float(np.vdot(damaged,damaged).real);nr=float(np.vdot(recovered,recovered).real)
            out.append({"seed":seed,"swaps":level,"accepted":accepted,"attempts":tries,
                "intensity_correlation":corr(recovered,ref),"pr_recovered":pr(recovered),
                "pr_reference":pr(ref),"lambda2":lambda2(edges),"edge_count":len(edges),
                "degree_sequence_preserved":bool(np.array_equal(degrees(edges),d0)),
                "relative_norm_drift":abs(nr-nd)/nd})
    return {"experiment":"OMEGA-LIGHT-PROGRESSIVE-REWIRING-009",
      "model":{"graph":"2D periodic 8x8 lattice","nodes":N,"edges":128,"degree":4,
      "gamma":GAMMA,"coupling":COUPLING,"dt":DT,"formation_steps":FORM,
      "intervention_steps":DAMAGE,"restored_topology_steps":RECOVER,
      "seeds":list(SEEDS),"swap_levels":LEVELS},
      "protocol":"Cumulative double-edge swaps; each accepted swap preserves every node degree and total edge count. Each topology is tested from the same formed state; original topology is restored for recovery.",
      "results":out}
if __name__=="__main__":print(json.dumps(run(),indent=2))
