"""OMEGA-LIGHT-026: degree-preserving rewiring vs adaptive rewiring.
Run: python experiments/rewiring_vs_adaptation_026.py
Requires numpy and scipy.
"""
import json
import numpy as np
from scipy.sparse import csr_matrix
N,DT,GAMMA=64,.01,.25
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8)
 for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
def adj(es):
 r=[];c=[]
 for u,v in es:r.extend((u,v));c.extend((v,u))
 return csr_matrix((np.ones(len(r)),(r,c)),shape=(N,N))
def initial(seed,t):
 rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
 amps=[
 .18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3),
 .15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3),
 .2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2),
 .16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7]
 return (amps[t]*np.exp(1j*rng.normal(0,.03,(8,8)))).ravel()
def sim(p,A,C):
 z=p.copy();out={}
 def f(q):return 1j*(C*(A@q)+GAMMA*np.abs(q)**2*q)
 for step in range(1,31):
  a=f(z);b=f(z+DT*a/2);c=f(z+DT*b/2);d=f(z+DT*c)
  z+=DT*(a+2*b+2*c+d)/6
  if step in (10,20,30):out[step]=z.copy()
 return out
def score(ref,cand):
 vals=[]
 for step in (10,20,30):
  a,b=ref[step],cand[step];x=np.abs(a)**2;y=np.abs(b)**2
  x=x-x.mean();y=y-y.mean();den=np.linalg.norm(x)*np.linalg.norm(y)
  corr=abs(x@y)/den if den else 1.
  ov=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b))
  vals.append((corr+ov)/2)
 return float(np.mean(vals))
def refs(cases,offset):
 A0=adj(BASE);out={}
 for t,C,s in cases:
  p=initial(offset+100*t+int(C*10)+s,t);out[t,C,s]=(p,sim(p,A0,C))
 return out
def evaluate(g,rs):
 A=adj(g)
 return np.array([score(ref,sim(p,A,C)) for (t,C,s),(p,ref) in rs.items()])
def swap(g,rng):
 g=list(g);i,j=rng.choice(len(g),2,replace=False);a,b=g[i];c,d=g[j]
 if len({a,b,c,d})<4:return None
 if rng.random()<.5:e1=tuple(sorted((a,d)));e2=tuple(sorted((c,b)))
 else:e1=tuple(sorted((a,c)));e2=tuple(sorted((b,d)))
 if e1==e2 or e1 in g or e2 in g:return None
 g[i]=e1;g[j]=e2;return sorted(g)
def run():
 train=[(t,C,s) for t in (0,2) for C in (.7,1.4) for s in (0,1)]
 test=[(t,C,s) for t in (0,2) for C in (.7,1.4) for s in (2,3)]
 tr=refs(train,11000);te=refs(test,22000)
 rng=np.random.default_rng(26026);random_rows=[];adaptive={}
 for k in (1,2,4,8):
  for j in range(3):
   g=BASE.copy()
   for _ in range(k):
    ng=swap(g,rng);tries=0
    while ng is None and tries<50:ng=swap(g,rng);tries+=1
    if ng is not None:g=ng
   v=evaluate(g,te)
   random_rows.append({"swaps":k,"replicate":j,"mean":float(v.mean()),"minimum":float(v.min())})
  g=BASE.copy()
  for _ in range(k):
   candidates=[]
   for _ in range(3):
    ng=swap(g,rng)
    if ng is not None:candidates.append((float(evaluate(ng,tr).mean()),ng))
   if candidates:g=max(candidates,key=lambda x:x[0])[1]
  v=evaluate(g,te)
  adaptive[str(k)]={"heldout_mean":float(v.mean()),"heldout_minimum":float(v.min()),
                    "training_mean":float(evaluate(g,tr).mean())}
 base=evaluate(BASE,te)
 return {"experiment":"OMEGA-LIGHT-026","model":"2D periodic DNLS 8x8; gamma=.25; dt=.01; RK4; C=.7,1.4; horizon 30",
 "train_cases":len(train),"heldout_cases":len(test),"templates":[0,2],
 "score":"Mean of intensity-pattern Pearson correlation and global-phase-invariant complex-state overlap at steps 10,20,30",
 "baseline":{"mean":float(base.mean()),"minimum":float(base.min())},
 "random_rewiring":random_rows,"adaptive_rewiring":adaptive,
 "limitations":"Small pilot: 8 held-out cases, 3 random replicates per swap count, 3 candidate swaps sampled per adaptive step, two of four spatial templates, short horizon. No claim of statistical significance or general superiority."}
if __name__=="__main__":print(json.dumps(run(),indent=2))
