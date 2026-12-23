"""OMEGA-LIGHT-031: temporal edge influence.
Run: python experiments/temporal_edge_influence_031.py
Requires numpy and scipy.
"""
import json
import numpy as np
from scipy.stats import spearmanr
N,DT=64,.01
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8)
             for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
def adj(edges):
    a=np.zeros((64,64))
    for u,v in edges:a[u,v]=a[v,u]=1.
    return a
def initial(seed,t):
    rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
    if t==0:amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
    elif t==1:amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
    elif t==2:amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
    else:amp=.16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7
    return (amp*np.exp(1j*rng.normal(0,.03,(8,8)))).ravel()
def init_new(seed,t):
    rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
    if t==0:
        r=np.sqrt((x-3.5)**2+(y-3.5)**2);amp=.18+.65*np.exp(-((r-2.1)**2)/.55)
    elif t==1:amp=.2+.5*np.exp(-((x-y-1.2)**2)/1.)+.25*np.exp(-((x+y-8)**2)/1.4)
    elif t==2:amp=.2+.22*(1+np.sin(np.pi*x/2))*(1+np.cos(np.pi*y/2))/4
    else:amp=.15+.45*np.exp(-((x-1)**2+(y-5)**2)/.7)+.38*np.exp(-((x-4)**2+(y-2)**2)/.6)+.4*np.exp(-((x-6)**2+(y-6)**2)/.8)
    return (amp*np.exp(1j*rng.normal(0,.05,(8,8)))).ravel()
def rk4(z,A,C,g):
    def f(q):return 1j*(C*(A@q)+g*np.abs(q)**2*q)
    a=f(z);b=f(z+DT*a/2);c=f(z+DT*b/2);d=f(z+DT*c)
    return z+DT*(a+2*b+2*c+d)/6
def metric(a,b):
    x=np.abs(a)**2;y=np.abs(b)**2;x-=x.mean();y-=y.mean()
    den=np.linalg.norm(x)*np.linalg.norm(y);corr=abs(x@y)/den if den>1e-14 else 1.
    ov=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b))
    return float(.5*(corr+ov))
def damage(p,C,g,e,window):
    A0=adj(BASE);A1=A0.copy();u,v=e;A1[u,v]=A1[v,u]=0.
    z=p.copy();ref=p.copy()
    for k in range(1,201):
        A=A1 if window[0]<k<=window[1] else A0
        z=rk4(z,A,C,g);ref=rk4(ref,A0,C,g)
    return 1-metric(ref,z)
def run():
    train=[]
    for t in range(4):
        for C in (.7,1.4):
            p=initial(61000+100*t+int(C*10),t);train.append((p,C,.25))
    test_all=[]
    for t in range(4):
        for g in (.15,.35):
            for C in (.5,1.8):
                for s in range(3):
                    p=init_new(72000+1000*t+int(g*100)+int(C*10)+s,t)
                    test_all.append((p,C,g))
    test=[test_all[i] for i in np.linspace(0,len(test_all)-1,12,dtype=int)]
    ids=np.linspace(0,len(BASE)-1,24,dtype=int);edges=[BASE[i] for i in ids]
    windows={"early":(0,30),"middle":(70,100),"late":(170,200)}
    tr={};te={}
    for name,win in windows.items():
        tr[name]=[float(np.mean([damage(p,C,g,e,win) for p,C,g in train])) for e in edges]
        te[name]=[float(np.mean([damage(p,C,g,e,win) for p,C,g in test])) for e in edges]
    cross={a:{b:float(spearmanr(tr[a],te[b]).statistic) for b in windows} for a in windows}
    temporal={a:{b:float(spearmanr(tr[a],tr[b]).statistic) for b in windows} for a in windows}
    return {"experiment":"OMEGA-LIGHT-TEMPORAL-EDGE-INFLUENCE-031",
            "model":"2D periodic DNLS 8x8, 64 nodes, 128 edges, RK4 dt=.01; training gamma=.25 C=.7/1.4; test gamma=.15/.35 C=.5/1.8",
            "probe_edges":len(edges),"training_cases":len(train),"test_cases":len(test),
            "windows":windows,"train_edge_damage":tr,"test_edge_damage":te,
            "train_to_test_spearman":cross,"train_temporal_rank_spearman":temporal,
            "limits":"24 sampled edges only; 8 train and 16 test cases; edge is removed only during a 30-step window and then restored; endpoint is step 200. Rank correlations are exploratory and do not establish causality outside this DNLS model."}
if __name__=="__main__":print(json.dumps(run(),indent=2))
