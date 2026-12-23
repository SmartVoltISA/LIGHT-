"""OMEGA-LIGHT-029: multi-horizon topology selection and transfer test.
Run: python experiments/multihorizon_adaptation_029.py
Requires NumPy.
"""
import json
import numpy as np
N,DT=64,.01
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8)
             for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
def adj(edges):
    a=np.zeros((64,64))
    for u,v in edges:a[u,v]=a[v,u]=1.
    return a
def initial(seed,t,train=False):
    rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
    if train:
        if t==0: amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
        elif t==1: amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
        elif t==2: amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
        else: amp=.16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7
        noise=.03
    else:
        if t==0:
            r=np.sqrt((x-3.5)**2+(y-3.5)**2);amp=.18+.65*np.exp(-((r-2.1)**2)/.55)
        elif t==1: amp=.2+.5*np.exp(-((x-y-1.2)**2)/1.)+.25*np.exp(-((x+y-8)**2)/1.4)
        elif t==2: amp=.2+.22*(1+np.sin(np.pi*x/2))*(1+np.cos(np.pi*y/2))/4
        else: amp=.15+.45*np.exp(-((x-1)**2+(y-5)**2)/.7)+.38*np.exp(-((x-4)**2+(y-2)**2)/.6)+.4*np.exp(-((x-6)**2+(y-6)**2)/.8)
        noise=.05
    return (amp*np.exp(1j*rng.normal(0,noise,(8,8)))).ravel()
def integrate(p,A,C,gamma):
    z=p.copy();out={}
    def f(q):return 1j*(C*(A@q)+gamma*np.abs(q)**2*q)
    for k in range(1,201):
        a=f(z);b=f(z+DT*a/2);c=f(z+DT*b/2);d=f(z+DT*c)
        z+=DT*(a+2*b+2*c+d)/6
        if k in (30,100,200):out[k]=z.copy()
    return out
def metric(a,b):
    x=np.abs(a)**2;y=np.abs(b)**2;x-=x.mean();y-=y.mean()
    den=np.linalg.norm(x)*np.linalg.norm(y);corr=abs(x@y)/den if den>1e-14 else 1.
    ov=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b))
    return float(.5*(corr+ov))
def scores(ref,got):return {h:metric(ref[h],got[h]) for h in (30,100,200)}
def swap(edges,rng):
    es=list(edges);m=len(es)
    for _ in range(200):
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
        for v in np.flatnonzero(A[u]):
            if int(v) not in seen:seen.add(int(v));stack.append(int(v))
    return len(seen)==64
def eval_graph(edges,cases):
    A=adj(edges);arr={h:[] for h in (30,100,200)}
    for p,ref,C,gamma in cases:
        z=scores(ref,integrate(p,A,C,gamma))
        for h in arr:arr[h].append(z[h])
    return ({h:float(np.mean(v)) for h,v in arr.items()},
            {h:float(np.min(v)) for h,v in arr.items()})
def run():
    A0=adj(BASE)
    train=[]
    for t in range(4):
        for C in (.7,1.4):
            p=initial(61000+100*t+int(C*10),t,True)
            train.append((p,integrate(p,A0,C,.25),C,.25))
    test=[]
    for t in range(4):
        for gamma in (.15,.35):
            for C in (.5,1.8):
                for s in range(3):
                    p=initial(72000+1000*t+int(gamma*100)+int(C*10)+s,t,False)
                    test.append((p,integrate(p,A0,C,gamma),C,gamma))
    rng=np.random.default_rng(29029);pool=[]
    for _ in range(20):
        g=BASE.copy()
        for _ in range(4):g=swap(g,rng)
        if connected(g):pool.append(g)
    if len(pool)!=20:raise RuntimeError("Candidate pool incomplete")
    train_eval=[]
    for g in pool:
        m,mi=eval_graph(g,train)
        train_eval.append({"means":m,"mins":mi})
    short=max(range(20),key=lambda i:train_eval[i]["means"][30])
    long=max(range(20),key=lambda i:train_eval[i]["means"][200])
    multi=max(range(20),key=lambda i:min(train_eval[i]["means"].values())+.25*np.mean(list(train_eval[i]["means"].values())))
    random_idx=0
    picks={"short":short,"long":long,"multi":multi,"random_unselected":random_idx}
    tests={}
    for name,i in picks.items():
        m,mi=eval_graph(pool[i],test);tests[name]={"candidate_index":i,"means":m,"mins":mi}
    all_random=[eval_graph(g,test) for g in pool]
    pool_summary={}
    for h in (30,100,200):
        v=np.array([m[h] for m,mi in all_random])
        pool_summary[str(h)]={"mean":float(v.mean()),"sd":float(v.std(ddof=1)),
            "best":float(v.max()),"worst":float(v.min()),
            "multi_selected":tests["multi"]["means"][h],
            "multi_selected_min":tests["multi"]["mins"][h]}
    deg=np.zeros(64,dtype=int)
    for u,v in pool[multi]:deg[u]+=1;deg[v]+=1
    return {"experiment":"OMEGA-LIGHT-MULTIHORIZON-ADAPTATION-029",
      "model":"2D periodic DNLS 8x8; 64 nodes; 128 edges; RK4 dt=.01",
      "training_cases":len(train),"heldout_cases":len(test),"candidate_pool":len(pool),
      "swaps_per_candidate":4,"same_candidate_evaluation_budget":20,
      "selection":{"short_horizon_candidate":short,"long_horizon_candidate":long,
                   "multi_horizon_candidate":multi,"random_unselected_candidate":random_idx},
      "selected_test_results":tests,"random_pool_test_distribution":pool_summary,
      "multi_selected_degree_min":int(deg.min()),"multi_selected_degree_max":int(deg.max()),
      "multi_selected_connected":connected(pool[multi]),
      "multi_selected_edges":[list(e) for e in pool[multi]],
      "candidate_train_means":[r["means"] for r in train_eval],
      "limitations":"20 candidates from one random pool; 8 training and 48 held-out cases; four new templates and two gamma/two coupling settings; selected candidate may overfit training objective. DNLS toy model only."}
if __name__=="__main__":print(json.dumps(run(),indent=2))
