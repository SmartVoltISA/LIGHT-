"""OMEGA-LIGHT-ROBUST-MINIMUM-025: candidate search on held-out DNLS scenarios.
Requires numpy. Run: python experiments/robust_minimum_025.py
"""
import json
import numpy as np
N, DT, GAMMA = 64, .01, .25
BASE = sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8)
               for v in (y*8+(x+1)%8, ((y+1)%8)*8+x)})
def adj(edges):
    a=np.zeros((N,N))
    for u,v in edges: a[u,v]=a[v,u]=1
    return a
def initial(seed,t=0):
    rng=np.random.default_rng(seed); y,x=np.mgrid[0:8,0:8]
    if t==0: amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
    elif t==1: amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
    elif t==2: amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
    else: amp=.16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7
    return (amp*np.exp(1j*rng.normal(0,.03,(8,8)))).ravel()
def sim(p,A,C):
    z=p.copy(); out={}
    def f(q): return 1j*(C*(A@q)+GAMMA*np.abs(q)**2*q)
    for step in range(1,61):
        a=f(z); b=f(z+DT*a/2); c=f(z+DT*b/2); d=f(z+DT*c)
        z+=DT*(a+2*b+2*c+d)/6
        if step in (20,40,60): out[step]=z.copy()
    return out
def score(ref,cand):
    vals=[]
    for step in (20,40,60):
        a,b=ref[step],cand[step]; x=np.abs(a)**2; y=np.abs(b)**2
        x=x-x.mean(); y=y-y.mean(); den=np.linalg.norm(x)*np.linalg.norm(y)
        corr=abs(x@y)/den if den else 1.
        overlap=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b))
        vals.append(.5*(corr+overlap))
    return float(np.mean(vals))
def graph_stats(edges):
    A=adj(edges); deg=A.sum(0); seen={0}; stack=[0]
    while stack:
        u=stack.pop()
        for v in np.flatnonzero(A[u]):
            if int(v) not in seen: seen.add(int(v)); stack.append(int(v))
    return len(seen)==64, int(deg.min()), int((deg==0).sum())
def run():
    A0=adj(BASE)
    train=[(t,C,s) for t in range(4) for C in (.7,1.4) for s in range(4)]
    test=[(t,C,s) for t in range(4) for C in (.7,1.4) for s in range(4,8)]
    refs={}
    for t,C,s in train:
        p=initial(12000+100*t+10*int(C*10)+s,t); refs[t,C,s]=(p,sim(p,A0,C))
    costs=[]
    for e in BASE:
        A=adj([x for x in BASE if x!=e]); v=[]
        for t,C,s in train:
            p,r=refs[t,C,s]; v.append(1-score(r,sim(p,A,C)))
        costs.append((float(np.mean(v)),e))
    costs.sort()
    pool=[e for _,e in costs[:32]]
    test_refs={}
    for t,C,s in test:
        p=initial(22000+100*t+10*int(C*10)+s,t); test_refs[t,C,s]=(p,sim(p,A0,C))
    rng=np.random.default_rng(25025); rows=[]
    for k in (2,4,6,8,10,12):
        combos=[tuple(e for _,e in costs[:k])]; seen=set()
        while len(combos)<13:
            idx=tuple(sorted(rng.choice(len(pool),size=k,replace=False)))
            if idx not in seen: seen.add(idx); combos.append(tuple(pool[i] for i in idx))
        for ci,removed in enumerate(combos):
            rem=set(removed); g=[e for e in BASE if e not in rem]
            connected,mindeg,isolated=graph_stats(g)
            if not connected or mindeg<2: continue
            A=adj(g); vals=[score(ref,sim(p,A,C)) for (t,C,s),(p,ref) in test_refs.items()]
            rows.append({"k":k,"candidate":ci,"mean":float(np.mean(vals)),
                         "min":float(np.min(vals)),"p10":float(np.quantile(vals,.1)),
                         "connected":connected,"min_degree":mindeg,"isolated":isolated,
                         "removed":[list(e) for e in sorted(rem)]})
    summary=[]
    for k in (2,4,6,8,10,12):
        group=sorted([r for r in rows if r["k"]==k],key=lambda r:(r["min"],r["mean"]),reverse=True)
        if group:
            b=group[0]
            summary.append({"removed":k,"candidates":len(group),"best_by_worst_case":
                {"mean":b["mean"],"minimum":b["min"],"p10":b["p10"],
                 "min_degree":b["min_degree"],"removed_edges":b["removed"]}})
    return {"experiment":"OMEGA-LIGHT-ROBUST-MINIMUM-025","train_cases":len(train),
            "heldout_cases":len(test),"candidate_rows":len(rows),
            "criterion":"connected; minimum degree >=2; mean >=0.95; 10th percentile >=0.90",
            "summary":summary,"all_candidates":rows,
            "limitations":"Finite candidate search; only 32 held-out cases from four fixed spatial templates. Not a proof of global minimality or physical equivalence."}
if __name__=="__main__": print(json.dumps(run(),indent=2))
