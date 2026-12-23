"""OMEGA-LIGHT-TRANSFER-028: transfer test on unseen templates and parameters.
Run: python experiments/transfer_generalization_028.py
Requires numpy and scipy.
"""
import json
import numpy as np
N, DT = 64, .01
BASE = sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8)
               for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
def adjacency(edges):
    a=np.zeros((64,64))
    for u,v in edges: a[u,v]=a[v,u]=1.
    return a
def initial(seed,t,training=False):
    rng=np.random.default_rng(seed); y,x=np.mgrid[0:8,0:8]
    if training:
        if t==0: amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
        elif t==1: amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
        elif t==2: amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
        else: amp=.16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7
        noise=.03
    else:
        if t==0:
            r=np.sqrt((x-3.5)**2+(y-3.5)**2); amp=.18+.65*np.exp(-((r-2.1)**2)/.55)
        elif t==1: amp=.2+.5*np.exp(-((x-y-1.2)**2)/1.)+.25*np.exp(-((x+y-8)**2)/1.4)
        elif t==2: amp=.2+.22*(1+np.sin(np.pi*x/2))*(1+np.cos(np.pi*y/2))/4
        else: amp=.15+.45*np.exp(-((x-1)**2+(y-5)**2)/.7)+.38*np.exp(-((x-4)**2+(y-2)**2)/.6)+.4*np.exp(-((x-6)**2+(y-6)**2)/.8)
        noise=.05
    return (amp*np.exp(1j*rng.normal(0,noise,(8,8)))).ravel()
def evolve(p,A,C,gamma):
    z=p.copy(); out={}
    def f(q): return 1j*(C*(A@q)+gamma*np.abs(q)**2*q)
    for k in range(1,201):
        a=f(z); b=f(z+DT*a/2); c=f(z+DT*b/2); d=f(z+DT*c)
        z+=DT*(a+2*b+2*c+d)/6
        if k in (30,100,200): out[k]=z.copy()
    return out
def metric(a,b):
    x=np.abs(a)**2; y=np.abs(b)**2; x=x-x.mean(); y=y-y.mean()
    den=np.linalg.norm(x)*np.linalg.norm(y)
    corr=abs(x@y)/den if den>1e-14 else 1.
    overlap=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b))
    return float(.5*(corr+overlap))
def score(ref,got): return {h:metric(ref[h],got[h]) for h in (30,100,200)}
def swap(edges,rng):
    es=list(edges); m=len(es)
    for _ in range(200):
        i,j=rng.choice(m,2,replace=False); a,b=es[i]; c,d=es[j]
        if len({a,b,c,d})<4: continue
        if rng.random()<.5: n1=tuple(sorted((a,d))); n2=tuple(sorted((c,b)))
        else: n1=tuple(sorted((a,c))); n2=tuple(sorted((b,d)))
        rest=set(es); rest.discard(es[i]); rest.discard(es[j])
        if n1==n2 or n1 in rest or n2 in rest: continue
        es[i]=n1; es[j]=n2
        return sorted(es)
    return es
def connected(edges):
    A=adjacency(edges); seen={0}; stack=[0]
    while stack:
        u=stack.pop()
        for v in np.flatnonzero(A[u]):
            if int(v) not in seen: seen.add(int(v)); stack.append(int(v))
    return len(seen)==64
def evaluate(edges,cases):
    A=adjacency(edges); rows=[]
    for p,ref,C,gamma in cases: rows.append(score(ref,evolve(p,A,C,gamma)))
    means={str(h):float(np.mean([r[h] for r in rows])) for h in (30,100,200)}
    mins={str(h):float(np.min([r[h] for r in rows])) for h in (30,100,200)}
    return means,mins,rows
def train_objective(edges,cases):
    means,_,_=evaluate(edges,cases)
    vals=[means[str(h)] for h in (30,100,200)]
    return min(vals)+.25*float(np.mean(vals)),means
def run():
    A0=adjacency(BASE)
    train=[]
    for t in range(4):
        for C in (.7,1.4):
            p=initial(61000+100*t+int(C*10),t,True)
            train.append((p,evolve(p,A0,C,.25),C,.25))
    rng=np.random.default_rng(28028); adaptive=BASE.copy(); trace=[]; adaptive_eval_count=0
    for rnd in range(4):
        candidates=[]
        for _ in range(5):
            g=swap(adaptive,rng); adaptive_eval_count+=1
            if g!=adaptive and connected(g):
                val,means=train_objective(g,train); candidates.append((val,g,means))
        if candidates:
            candidates.sort(key=lambda x:x[0],reverse=True)
            _,adaptive,means=candidates[0]
            trace.append({"round":rnd+1,"training_objective":float(candidates[0][0]),"training_means":means})
    rng=np.random.default_rng(28029); random_candidates=[]
    for j in range(20):
        g=BASE.copy()
        for _ in range(4): g=swap(g,rng)
        if connected(g):
            val,means=train_objective(g,train)
            random_candidates.append((val,g,means))
    random_candidates.sort(key=lambda x:x[0],reverse=True)
    test=[]
    for t in range(4):
        for gamma in (.15,.35):
            for C in (.5,1.8):
                for s in range(3):
                    seed=72000+1000*t+int(gamma*100)+int(C*10)+s
                    p=initial(seed,t,False); ref=evolve(p,A0,C,gamma)
                    test.append((p,ref,C,gamma))
    am,amin,arows=evaluate(adaptive,test)
    rm,rmin,rrows=evaluate(random_candidates[0][1],test)
    bm,bmin,_=evaluate(BASE,test)
    all_random=[]
    for val,g,_ in random_candidates:
        m,mi,_=evaluate(g,test); all_random.append({"training_objective":val,"test_means":m,"test_minima":mi})
    paired={}
    rng=np.random.default_rng(28030)
    for h in (30,100,200):
        d=np.array([arows[i][h]-rrows[i][h] for i in range(len(test))])
        boots=np.array([np.mean(rng.choice(d,size=len(d),replace=True)) for _ in range(5000)])
        paired[str(h)]={"mean_difference":float(d.mean()),"adaptive_wins":int(np.sum(d>0)),
                        "random_wins":int(np.sum(d<0)),
                        "bootstrap_95_ci":[float(np.quantile(boots,.025)),float(np.quantile(boots,.975))]}
    summary={}
    for h in (30,100,200):
        arr=[r["test_means"][str(h)] for r in all_random]
        summary[str(h)]={"baseline_mean":bm[str(h)],"adaptive_mean":am[str(h)],"adaptive_min":amin[str(h)],
                         "random_search_selected_mean":rm[str(h)],"random_search_selected_min":rmin[str(h)],
                         "random20_mean":float(np.mean(arr)),"random20_sd":float(np.std(arr,ddof=1)),
                         "random20_best":float(np.max(arr)),"random20_worst":float(np.min(arr))}
    deg=np.zeros(64,dtype=int)
    for u,v in adaptive: deg[u]+=1; deg[v]+=1
    return {"experiment":"OMEGA-LIGHT-TRANSFER-028","training_cases":len(train),"heldout_cases":len(test),
            "adaptive_candidate_evaluations":adaptive_eval_count,"random_candidate_evaluations":len(random_candidates),
            "adaptive_rounds":trace,"horizon_summary":summary,"paired_adaptive_minus_random_selected":paired,
            "adaptive_graph":{"connected":connected(adaptive),"all_degrees_four":bool(np.all(deg==4)),
                              "edges":[list(e) for e in adaptive]},
            "random_search_selected_training_objective":random_candidates[0][0],
            "random_search_candidate_count":len(random_candidates),
            "random_candidates_test":all_random,
            "protocol":"Training uses four previous spatial families, gamma=.25, C=.7/1.4. Held-out uses four new spatial families, gamma=.15/.35, C=.5/1.8, three seeds per combination.",
            "metric":"Mean of intensity-pattern absolute Pearson correlation and global-phase-invariant complex-state overlap at steps 30,100,200.",
            "limitations":"Finite graph search, 8 training and 48 held-out cases, four new but fixed templates, short-to-medium simulation horizon, DNLS toy model only. Results do not establish a physical law."}
if __name__=="__main__": print(json.dumps(run(),indent=2))
