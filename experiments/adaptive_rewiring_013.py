"""Ω-LIGHT-013: compare fixed, random, state-adaptive and anti-adaptive rewiring."""
import numpy as np, json
SIDE=8; N=64; DT=.01; GAMMA=.25; COUPLING=1.0
FORMATION_STEPS=300; ROUNDS=6; STEPS_PER_ROUND=50; SWAPS_PER_ROUND=4; SEEDS=range(8)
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
def degree(edges):
    d=np.zeros(N,int)
    for u,v in edges:d[u]+=1;d[v]+=1
    return d
def rhs(z,a):return 1j*(COUPLING*(a@z)+GAMMA*np.abs(z)**2*z)
def evolve(z,a,steps):
    z=z.copy()
    for _ in range(steps):
        k1=rhs(z,a);k2=rhs(z+DT*k1/2,a);k3=rhs(z+DT*k2/2,a);k4=rhs(z+DT*k3,a)
        z+=DT*(k1+2*k2+2*k3+k4)/6
    return z
def initial(seed):
    rng=np.random.default_rng(12300+seed)
    yy,xx=np.mgrid[0:SIDE,0:SIDE]
    def pd(x,c):return np.minimum(np.abs(x-c),SIDE-np.abs(x-c))
    amp=.25+1.2*np.exp(-(pd(xx,1.5)**2+pd(yy,2.)**2)/2)+.9*np.exp(-(pd(xx,5.5)**2+pd(yy,5.)**2)/2.8)
    phase=.1*rng.normal(size=(SIDE,SIDE))
    z=(amp*np.exp(1j*phase)).ravel()
    return z+.002*(rng.normal(size=N)+1j*rng.normal(size=N))
def rewire(edges,rng,intensity,mode,nswap):
    cur=list(edges); edge_set=set(cur); accepted=tries=0
    while accepted<nswap and tries<nswap*150+150:
        tries+=1;i,j=rng.choice(len(cur),2,replace=False)
        a,b=cur[i];c,d=cur[j]
        if len({a,b,c,d})<4:continue
        candidates=[(tuple(sorted((a,c))),tuple(sorted((b,d)))),
                    (tuple(sorted((a,d))),tuple(sorted((b,c))))]
        valid=[]
        for e1,e2 in candidates:
            if e1==e2 or e1 in edge_set or e2 in edge_set:continue
            score=abs(intensity[e1[0]]-intensity[e1[1]])+abs(intensity[e2[0]]-intensity[e2[1]])
            valid.append((score,e1,e2))
        if not valid:continue
        if mode=="random":_,e1,e2=valid[int(rng.integers(len(valid)))]
        elif mode=="anti":_,e1,e2=max(valid,key=lambda q:q[0])
        else:_,e1,e2=min(valid,key=lambda q:q[0])
        edge_set.remove(cur[i]);edge_set.remove(cur[j]);edge_set.update((e1,e2))
        cur[i],cur[j]=e1,e2;accepted+=1
    return sorted(cur),accepted
def correlation(x,y):
    return float(np.corrcoef(x,y)[0,1])
def spatial_ac(x):
    v=np.asarray(x).reshape(SIDE,SIDE).astype(float);v=v-v.mean()
    f=np.fft.fft2(v);a=np.fft.ifft2(np.abs(f)**2).real
    return a/(a[0,0]+1e-15)
def spatial_similarity(x,y):
    a=spatial_ac(x).ravel()[1:];b=spatial_ac(y).ravel()[1:]
    return float(np.corrcoef(a,b)[0,1])
def mean_edge_difference(edges,intensity):
    return float(np.mean([abs(intensity[u]-intensity[v]) for u,v in edges]))
def run():
    base=base_edges();a0=adjacency(base);rows=[]
    for seed in SEEDS:
        formed=evolve(initial(seed),a0,FORMATION_STEPS)
        for mode in ("fixed","random","adaptive","anti"):
            edges=list(base);z=formed.copy();swaps=0
            for round_index in range(ROUNDS):
                if mode!="fixed":
                    edges,accepted=rewire(edges,np.random.default_rng(
                        50000+seed*1000+round_index+(0 if mode=="random" else 100 if mode=="adaptive" else 200)),
                        np.abs(z)**2,mode,SWAPS_PER_ROUND)
                    swaps+=accepted
                    if accepted!=SWAPS_PER_ROUND:raise RuntimeError("Could not complete matched swap budget")
                z=evolve(z,adjacency(edges),STEPS_PER_ROUND)
            p=np.abs(z)**2
            rows.append({"seed":seed,"condition":mode,
                "state_density_correlation_vs_fixed":None,
                "participation_ratio":float(p.sum()**2/(p@p)),
                "mean_edge_intensity_difference":mean_edge_difference(edges,p),
                "accepted_swaps":swaps,"edge_count":len(edges),
                "degree_sequence_preserved":bool(np.array_equal(degree(edges),degree(base))),
                "norm_relative_drift_from_formed":float(abs(np.vdot(z,z).real-np.vdot(formed,formed).real)/np.vdot(formed,formed).real),
                "intensity":p.tolist()})
        fixed=next(r for r in rows if r["seed"]==seed and r["condition"]=="fixed")
        fp=np.array(fixed["intensity"])
        for r in rows:
            if r["seed"]==seed:
                p=np.array(r["intensity"])
                r["state_density_correlation_vs_fixed"]=correlation(p,fp)
                r["spatial_autocorrelation_similarity_vs_fixed"]=spatial_similarity(p,fp)
                r.pop("intensity")
    return {"experiment":"OMEGA-LIGHT-ADAPTIVE-REWIRING-013",
      "model":{"type":"2D periodic DNLS toy model","side":SIDE,"nodes":N,"edges":128,
      "base_degree":4,"gamma":GAMMA,"coupling":COUPLING,"dt":DT,
      "formation_steps":FORMATION_STEPS,"rewiring_rounds":ROUNDS,
      "steps_per_round":STEPS_PER_ROUND,"swaps_per_round":SWAPS_PER_ROUND,
      "total_swaps_per_dynamic_condition":ROUNDS*SWAPS_PER_ROUND,"seeds":list(SEEDS),
      "initial_condition":"two separated smooth Gaussian amplitude peaks with weak random phase and complex noise"},
      "conditions":{"fixed":"no topology changes","random":"four random valid degree-preserving edge swaps per round",
      "adaptive":"four degree-preserving swaps per round chosen to minimize endpoint intensity differences",
      "anti":"four degree-preserving swaps per round chosen to maximize endpoint intensity differences"},
      "results":rows}
if __name__=="__main__":print(json.dumps(run(),indent=2))
