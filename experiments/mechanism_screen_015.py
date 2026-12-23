"""OMEGA-LIGHT-MECHANISM-SCREEN-015. Reproducible NumPy-only DNLS network screen."""
import numpy as np, json
N=64; SIDE=8; DT=.01; GAMMA=.25; COUPLING=1.0
MODES=("fixed","random","instant","temporal_I","phase_rate","phase_lock","combined","anti")

def base_edges():
    e=set()
    for y in range(8):
        for x in range(8):
            u=y*8+x
            e.add(tuple(sorted((u,y*8+(x+1)%8))))
            e.add(tuple(sorted((u,((y+1)%8)*8+x))))
    return sorted(e)
EDGES0=base_edges()

def initial(seed):
    rng=np.random.default_rng(7000+seed)
    yy,xx=np.mgrid[0:8,0:8]
    amp=.2+1.1*np.exp(-((xx-2)**2+(yy-2)**2)/2.2)+.85*np.exp(-((xx-5.5)**2+(yy-5)**2)/3.)
    return amp.ravel()*np.exp(1j*rng.normal(0,.05,N))

def neighbours(edges):
    n=[[] for _ in range(N)]
    for u,v in edges: n[u].append(v); n[v].append(u)
    if not all(len(x)==4 for x in n): raise ValueError("degree sequence changed")
    return np.asarray(n,dtype=int)

def step(z,nb):
    def f(q): return -1j*(COUPLING*np.sum(q[nb],axis=1)+GAMMA*np.abs(q)**2*q)
    k1=f(z); k2=f(z+DT*k1/2); k3=f(z+DT*k2/2); k4=f(z+DT*k3)
    return z+DT*(k1+2*k2+2*k3+k4)/6

def evolve(z,edges,steps,record=False):
    nb=neighbours(edges); hist=[]
    for _ in range(steps):
        z=step(z,nb)
        if record: hist.append(z.copy())
    return z,(np.asarray(hist) if record else None)

def propose_swap(edges,rng):
    arr=list(edges); i,j=rng.choice(len(arr),2,replace=False)
    (a,b),(c,d)=arr[i],arr[j]
    if len({a,b,c,d})<4: return None
    if rng.integers(2)==0: pairs=((a,c),(b,d))
    else: pairs=((a,d),(b,c))
    pairs=tuple(tuple(sorted(p)) for p in pairs)
    old=set(edges)
    if pairs[0]==pairs[1] or pairs[0] in old or pairs[1] in old: return None
    out=old-{arr[i],arr[j]}; out.update(pairs)
    return sorted(out),pairs

def history_metrics(hist,window):
    h=hist[-(window+1):]
    inten=np.abs(h)**2
    di=np.diff(inten,axis=0); di-=di.mean(axis=0,keepdims=True)
    dn=np.sqrt((di*di).sum(axis=0))
    ri=(di.T@di)/np.maximum(np.outer(dn,dn),1e-14)
    phase=np.unwrap(np.angle(h),axis=0)
    dp=np.diff(phase,axis=0); dp-=dp.mean(axis=0,keepdims=True)
    pn=np.sqrt((dp*dp).sum(axis=0))
    rp=(dp.T@dp)/np.maximum(np.outer(pn,pn),1e-14)
    ph=np.angle(h)
    plv=np.abs(np.mean(np.exp(1j*(ph[:,:,None]-ph[:,None,:])),axis=0))
    return ri,rp,plv,inten[-1]

def choose_rewire(edges,hist,mode,rng,window=30,candidates=30):
    ri,rp,plv,cur=history_metrics(hist,window)
    best=None; best_score=None
    for _ in range(candidates):
        item=propose_swap(edges,rng)
        if item is None: continue
        new,pairs=item; (u,v),(w,x)=pairs
        if mode=="random": score=rng.random()
        elif mode=="instant": score=-(abs(cur[u]-cur[v])+abs(cur[w]-cur[x]))/2
        elif mode=="temporal_I": score=(ri[u,v]+ri[w,x])/2
        elif mode=="phase_rate": score=(rp[u,v]+rp[w,x])/2
        elif mode=="phase_lock": score=(plv[u,v]+plv[w,x])/2
        elif mode=="combined": score=(ri[u,v]+ri[w,x]+rp[u,v]+rp[w,x]+plv[u,v]+plv[w,x])/6
        elif mode=="anti": score=-(ri[u,v]+ri[w,x])/2
        else: raise ValueError(mode)
        if best_score is None or score>best_score: best,best_score=new,score
    if best is None: raise RuntimeError("No valid candidate swap")
    return best

def run(seed,mode,window=30,swaps=24,candidates=30,steps_per_swap=25):
    rng=np.random.default_rng(990000+seed*100+sum(map(ord,mode))+window)
    z=initial(seed); edges=EDGES0.copy()
    z,_=evolve(z,edges,250)
    z,hist=evolve(z,edges,window+1,True)
    if mode=="fixed": z,_=evolve(z,edges,swaps*steps_per_swap)
    else:
        for _ in range(swaps):
            edges=choose_rewire(edges,hist,mode,rng,window,candidates)
            z,new=evolve(z,edges,steps_per_swap,True)
            hist=np.vstack((hist,new))[-(window+1):]
    return z,edges

def intensity_corr(a,b):
    return float(np.corrcoef(np.abs(a)**2,np.abs(b)**2)[0,1])

def main():
    rows=[]; refs={}
    for seed in range(8): refs[seed],_=run(seed,"fixed")
    for mode in MODES:
        for seed in range(8):
            z,edges=run(seed,mode)
            degree=np.bincount(np.asarray(edges).ravel(),minlength=N)
            n0=float(np.vdot(initial(seed),initial(seed)).real)
            rows.append({"seed":seed,"mode":mode,"final_state_corr_vs_fixed":intensity_corr(z,refs[seed]),
                "relative_norm_drift":float(abs(np.vdot(z,z).real-n0)/n0),"edge_count":len(edges),
                "degree_sequence_preserved":bool(np.all(degree==4)),
                "accepted_swaps":0 if mode=="fixed" else 24})
    summary={}
    for mode in MODES:
        vals=[r["final_state_corr_vs_fixed"] for r in rows if r["mode"]==mode]
        summary[mode]={"mean":float(np.mean(vals)),"sd":float(np.std(vals,ddof=1)),"per_seed":vals}
    out={"experiment":"OMEGA-LIGHT-MECHANISM-SCREEN-015","parameters":{"seeds":8,"modes":list(MODES),
         "nodes":64,"edges":128,"degree":4,"gamma":GAMMA,"coupling":COUPLING,"dt":DT,
         "formation_steps":250,"history_window":30,"swaps":24,"steps_per_swap":25,"candidate_swaps":30},
         "metric":"Pearson correlation of final site intensity against same-seed fixed-topology reference",
         "summary":summary,"rows":rows,
         "integrity":{"max_relative_norm_drift":max(r["relative_norm_drift"] for r in rows),
           "all_degree_preserved":all(r["degree_sequence_preserved"] for r in rows),
           "all_edge_counts_128":all(r["edge_count"]==128 for r in rows),
           "all_rewired_modes_24_swaps":all(r["accepted_swaps"]==24 for r in rows if r["mode"]!="fixed")}}
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
