"""OMEGA-LIGHT temporal adaptive rewiring experiment 014 (NumPy only)."""
import json
import numpy as np
N, L, GAMMA, COUPLING, DT = 64, 8, 0.25, 1.0, 0.01
MODES = ("fixed", "random", "instant", "temporal", "anti_temporal")

def lattice_edges():
    edges=set()
    for y in range(L):
        for x in range(L):
            i=y*L+x
            for j in (y*L+(x+1)%L, ((y+1)%L)*L+x):
                edges.add(tuple(sorted((i,j))))
    return sorted(edges)
BASE_EDGES=lattice_edges()

def initial_state(seed):
    rng=np.random.default_rng(seed)
    yy,xx=np.mgrid[0:L,0:L]
    p1=np.exp(-((xx-2.0)**2+(yy-2.0)**2)/(2*1.1**2))
    p2=.75*np.exp(-((xx-5.5)**2+(yy-5.0)**2)/(2*1.3**2))
    amp=.25+.8*(p1.ravel()+p2.ravel())
    return amp*np.exp(1j*rng.normal(0,.03,N))

def adjacency(edges):
    a=np.zeros((N,N))
    for u,v in edges: a[u,v]=a[v,u]=1
    return a

def rhs(z,a): return -1j*(COUPLING*(a@z)+GAMMA*np.abs(z)**2*z)

def rk4_step(z,a):
    k1=rhs(z,a); k2=rhs(z+DT*k1/2,a); k3=rhs(z+DT*k2/2,a); k4=rhs(z+DT*k3,a)
    return z+DT*(k1+2*k2+2*k3+k4)/6

def evolve(z,edges,steps,record=False):
    a=adjacency(edges); hist=[]
    for _ in range(steps):
        z=rk4_step(z,a)
        if record: hist.append(np.abs(z)**2)
    return z,np.asarray(hist) if record else None

def try_swap(edges,e1,e2,pairing):
    a,b=e1; c,d=e2
    if len({a,b,c,d})<4: return None
    x,y=((a,c),(b,d)) if pairing==0 else ((a,d),(b,c))
    x,y=tuple(sorted(x)),tuple(sorted(y))
    current=set(edges)
    if x in current or y in current or x==y: return None
    out=current-{e1,e2}
    if x in out or y in out: return None
    out.update((x,y))
    return sorted(out)

def temporal_correlation(history):
    d=np.diff(history,axis=0); d=d-d.mean(axis=0,keepdims=True)
    norms=np.sqrt((d*d).sum(axis=0))
    r=(d.T@d)/np.maximum(np.outer(norms,norms),1e-15)
    np.fill_diagonal(r,0)
    return np.clip(r,-1,1)

def select_swap(edges,history,mode,rng,candidates=600):
    es=list(edges)
    r=temporal_correlation(history[-51:]) if mode in ("temporal","anti_temporal") else None
    intensity=history[-1] if mode=="instant" else None
    best=best_score=None
    for _ in range(candidates):
        idx=rng.choice(len(es),2,replace=False); e1,e2=es[idx[0]],es[idx[1]]
        pairing=int(rng.integers(2)); proposal=try_swap(edges,e1,e2,pairing)
        if proposal is None: continue
        a,b=e1; c,d=e2
        x,y=((a,c),(b,d)) if pairing==0 else ((a,d),(b,c))
        if mode in ("temporal","anti_temporal"):
            score=(r[x[0],x[1]]+r[y[0],y[1]])/2
            if mode=="anti_temporal": score=-score
        elif mode=="instant":
            score=-(abs(intensity[x[0]]-intensity[x[1]])+abs(intensity[y[0]]-intensity[y[1]]))/2
        else: score=rng.random()
        if best_score is None or score>best_score: best,best_score=proposal,score
    return best

def run_condition(seed,mode):
    offsets={"fixed":0,"random":1,"instant":2,"temporal":3,"anti_temporal":4}
    rng=np.random.default_rng(seed+10000*offsets[mode])
    z=initial_state(seed); edges=BASE_EDGES.copy()
    z,_=evolve(z,edges,300)
    z,history=evolve(z,edges,60,record=True); accepted=0
    if mode=="fixed": z,_=evolve(z,edges,300)
    else:
        for _ in range(6):
            for _ in range(4):
                proposal=select_swap(edges,history,mode,rng)
                if proposal is not None: edges=proposal; accepted+=1
            z,new=evolve(z,edges,50,record=True)
            history=np.vstack((history,new))[-120:]
    return z,edges,accepted

def main():
    data={m:[] for m in MODES}; drifts=[]
    for seed in range(8):
        ref,_,_=run_condition(seed,"fixed")
        for mode in MODES:
            z,edges,accepted=run_condition(seed,mode)
            data[mode].append(float(np.corrcoef(np.abs(z)**2,np.abs(ref)**2)[0,1]))
            n0=float(np.vdot(initial_state(seed),initial_state(seed)).real)
            drifts.append(abs(float(np.vdot(z,z).real)-n0)/n0)
            degree=np.bincount([v for e in edges for v in e],minlength=N)
            assert len(edges)==128 and np.all(degree==4)
            assert accepted==(0 if mode=="fixed" else 24)
    summary={m:{"mean":float(np.mean(v)),"sd":float(np.std(v,ddof=1)),"per_seed":v} for m,v in data.items()}
    out={"experiment":"OMEGA-LIGHT-TEMPORAL-ADAPTIVE-REWIRING-014","model":"2D periodic 8x8 focusing DNLS toy model",
      "parameters":{"N":64,"edges":128,"degree":4,"gamma":GAMMA,"coupling":COUPLING,"dt":DT,"formation_steps":300,
        "history_steps":60,"rounds":6,"swaps_per_round":4,"evolution_steps_per_round":50,"candidate_swaps_per_decision":600,"seeds":8},
      "metric":"Pearson correlation of final site-intensity vector against fixed-topology reference with same seed",
      "summary":summary,"max_relative_norm_drift":float(max(drifts)),"degree_sequence_preserved":True,
      "accepted_swaps_per_rewired_run":24}
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
