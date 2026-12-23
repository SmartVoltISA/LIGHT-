"""OMEGA-LIGHT-027: adaptive vs random degree-preserving rewiring.
Run: python experiments/adaptive_vs_random_027.py
Requires numpy and scipy.
"""
import json
import numpy as np
from scipy.sparse import csr_matrix
N,DT,GAMMA=64,.01,.25
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8)
             for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
def adj(edges):
    rr=[];cc=[]
    for u,v in edges: rr.extend((u,v));cc.extend((v,u))
    return csr_matrix((np.ones(len(rr)),(rr,cc)),shape=(N,N))
def initial(seed,t):
    rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
    if t==0: amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
    elif t==1: amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
    elif t==2: amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
    else: amp=.16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7
    return (amp*np.exp(1j*rng.normal(0,.03,(8,8)))).ravel()
def integrate(p,A,C):
    z=p.copy();out={}
    def f(q):return 1j*(C*(A@q)+GAMMA*np.abs(q)**2*q)
    for k in range(1,151):
        a=f(z);b=f(z+DT*a/2);c=f(z+DT*b/2);d=f(z+DT*c)
        z+=DT*(a+2*b+2*c+d)/6
        if k in (30,75,150):out[k]=z.copy()
    return out
def metric(a,b):
    x=np.abs(a)**2;y=np.abs(b)**2;x-=x.mean();y-=y.mean()
    den=np.linalg.norm(x)*np.linalg.norm(y);corr=abs(x@y)/den if den>1e-15 else 1.
    overlap=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b))
    return float(.5*(corr+overlap))
def score(ref,cand):return {h:metric(ref[h],cand[h]) for h in (30,75,150)}
def swap(edges,rng):
    es=list(edges);m=len(es)
    for _ in range(100):
        i,j=rng.choice(m,2,replace=False);a,b=es[i];c,d=es[j]
        if len({a,b,c,d})<4:continue
        if rng.random()<.5:n1=tuple(sorted((a,d)));n2=tuple(sorted((c,b)))
        else:n1=tuple(sorted((a,c)));n2=tuple(sorted((b,d)))
        rest=set(es);rest.discard(es[i]);rest.discard(es[j])
        if n1==n2 or n1 in rest or n2 in rest:continue
        es[i]=n1;es[j]=n2;return sorted(es)
    return es
def connected(edges):
    A=adj(edges);seen={0};stack=[0]
    while stack:
        u=stack.pop()
        for v in A.indices[A.indptr[u]:A.indptr[u+1]]:
            if int(v) not in seen:seen.add(int(v));stack.append(int(v))
    return len(seen)==64
def objective(edges,cases):
    A=adj(edges);vals={30:[],75:[],150:[]}
    for (t,C,s),(p,ref) in cases.items():
        got=score(ref,integrate(p,A,C))
        for h in vals:vals[h].append(got[h])
    return ({h:float(np.mean(v)) for h,v in vals.items()},
            {h:float(np.min(v)) for h,v in vals.items()})
def case_seed(t,C,s):return 50000+1000*t+int(C*100)+s
def run():
    train=[(t,C,0) for t in range(4) for C in (.7,1.4)]
    test=[(t,C,s) for t in range(4) for C in (.7,1.4) for s in (10,11)]
    A0=adj(BASE);rt={};rv={}
    for t,C,s in train+test:
        p=initial(case_seed(t,C,s),t);ref=integrate(p,A0,C)
        (rt if s==0 else rv)[(t,C,s)]=(p,ref)
    rng=np.random.default_rng(26026);adaptive=BASE.copy();trace=[]
    for step in range(3):
        candidates=[]
        for _ in range(5):
            g=swap(adaptive,rng)
            if g==adaptive or not connected(g):continue
            means,_=objective(g,rt)
            value=min(means.values())+.25*np.mean(list(means.values()))
            candidates.append((value,g,means))
        if not candidates:break
        candidates.sort(key=lambda z:z[0],reverse=True)
        _,adaptive,means=candidates[0]
        trace.append({"round":step+1,"train_means":means})
    adaptive_mean,adaptive_min=objective(adaptive,rv)
    rng=np.random.default_rng(27027);random=[]
    for rep in range(12):
        g=BASE.copy()
        for _ in range(3):g=swap(g,rng)
        if not connected(g):continue
        means,mins=objective(g,rv)
        random.append({"replicate":rep,"means":means,"mins":mins})
    summary={}
    for h in (30,75,150):
        vals=[r["means"][h] for r in random];worst=[r["mins"][h] for r in random]
        summary[str(h)]={"random_mean":float(np.mean(vals)),
                         "random_sd":float(np.std(vals,ddof=1)),
                         "random_worst_case_min":float(np.min(worst)),
                         "adaptive_mean":adaptive_mean[h],"adaptive_min":adaptive_min[h]}
    deg=np.zeros(N,dtype=int)
    for u,v in adaptive:deg[u]+=1;deg[v]+=1
    return {"experiment":"OMEGA-LIGHT-ADAPTIVE-VS-RANDOM-027",
            "model":"2D periodic DNLS 8x8; 64 nodes; 128 edges; gamma=.25; dt=.01; RK4",
            "train_cases":len(rt),"heldout_cases":len(rv),"adaptive_candidates_per_round":5,
            "adaptive_rounds":len(trace),"random_graphs":len(random),
            "rewiring":"3 accepted degree-preserving double-edge swaps (6 edge endpoints changed)",
            "metric":"Mean of intensity-pattern absolute Pearson correlation and global-phase-invariant complex-state overlap at steps 30,75,150",
            "adaptive_train_trace":trace,"horizon_summary":summary,
            "degree_preserved":bool(np.all(deg==4)),"connected":connected(adaptive),
            "adaptive_edges":[list(e) for e in adaptive],"random_replicates":random,
            "limitations":"Small sample: 8 train and 16 held-out cases, four fixed templates; 5 adaptive candidates per round vs 12 random graphs. Not compute-budget matched; one finite search; DNLS toy model only."}
if __name__=="__main__":print(json.dumps(run(),indent=2))
