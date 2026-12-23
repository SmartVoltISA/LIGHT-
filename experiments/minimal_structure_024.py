"""OMEGA-LIGHT-MINIMAL-STRUCTURE-024. NumPy/SciPy reproducible pruning study."""
import json, numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.stats import wilcoxon
N,DT,GAMMA=64,.01,.25
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8) for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
def adj(es):
 r=[];c=[]
 for u,v in es:r.extend((u,v));c.extend((v,u))
 return csr_matrix((np.ones(len(r)),(r,c)),shape=(N,N))
def initial(seed,t=0):
 rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
 if t==0:amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
 elif t==1:amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
 elif t==2:amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
 else:amp=.16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7
 return (amp*np.exp(1j*rng.normal(0,.03,(8,8)))).ravel()
def sim(p,A,C=1.,steps=60,snaps=(20,40,60)):
 z=p.copy();out={}
 def f(q):return 1j*(C*(A@q)+GAMMA*np.abs(q)**2*q)
 for k in range(1,steps+1):
  a=f(z);b=f(z+DT*a/2);c=f(z+DT*b/2);d=f(z+DT*c);z+=DT*(a+2*b+2*c+d)/6
  if k in snaps:out[k]=z.copy()
 return out
def score(ref,cand,snaps=(20,40,60)):
 vals=[]
 for k in snaps:
  a,b=ref[k],cand[k];x=np.abs(a)**2;y=np.abs(b)**2;x-=x.mean();y-=y.mean();den=np.linalg.norm(x)*np.linalg.norm(y);dc=abs(x@y)/den if den else 1.;ov=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b));vals.append(.5*(dc+ov))
 return float(np.mean(vals))
def prune(k,seed):
 rng=np.random.default_rng(seed);idx=set(rng.choice(len(BASE),size=k,replace=False));return [e for i,e in enumerate(BASE) if i not in idx]
def stats(g):
 a=adj(g);n,_=connected_components(a,directed=False);d=np.bincount(np.asarray(g).ravel(),minlength=N)
 return {"components":int(n),"min_degree":int(d.min()),"max_degree":int(d.max()),"isolated":int(np.sum(d==0))}
def run():
 # Random deletion baseline across 4 templates, two couplings and six seeds.
 random_rows=[]
 for k in (0,2,4,8,12,16,24,32):
  for t in range(4):
   for C in (.7,1.4):
    for s in range(6):
     seed=9000+1000*k+100*t+10*int(C>1)+s;p=initial(seed,t);ref=sim(p,adj(BASE),C)
     g=BASE if k==0 else prune(k,seed+77)
     random_rows.append((k,score(ref,sim(p,adj(g),C))))
 random_summary=[]
 for k in (0,2,4,8,12,16,24,32):
  v=np.array([x for kk,x in random_rows if kk==k])
  random_summary.append({"removed":k,"remaining":128-k,"n":len(v),"mean":float(v.mean()),"sd":float(v.std(ddof=1)),"min":float(v.min())})
 # Rank edge ablation costs using training seeds; evaluate ranked pruning on held-out seeds.
 train=[(t,C,s) for t in range(4) for C in (.7,1.4) for s in range(4)]
 test=[(t,C,s) for t in range(4) for C in (.7,1.4) for s in range(4,8)]
 refs={}
 for t,C,s in train:
  p=initial(12000+100*t+10*int(C*10)+s,t);refs[(t,C,s)]=(p,sim(p,adj(BASE),C))
 costs=[]
 for e in BASE:
  g=[z for z in BASE if z!=e];A=adj(g);v=[]
  for t,C,s in train:
   p,r=refs[(t,C,s)];v.append(1-score(r,sim(p,A,C)))
  costs.append((float(np.mean(v)),e))
 costs.sort()
 selected=[]
 for k in (2,4,8,12,16,24,32):
  removed={e for _,e in costs[:k]};g=[e for e in BASE if e not in removed];A=adj(g);sv=[];rv=[]
  for t,C,s in test:
   p=initial(22000+100*t+10*int(C*10)+s,t);r=sim(p,adj(BASE),C);sv.append(score(r,sim(p,A,C)))
   vals=[]
   for j in range(30):
    gr=prune(k,300000+10000*k+1000*t+100*int(C*10)+10*s+j);vals.append(score(r,sim(p,adj(gr),C)))
   rv.append(float(np.median(vals)))
  d=np.asarray(sv)-np.asarray(rv)
  selected.append({"removed":k,"remaining":128-k,"selected_mean":float(np.mean(sv)),"selected_min":float(np.min(sv)),"random_median_mean":float(np.mean(rv)),"wins":int(np.sum(d>0)),"paired_difference":float(np.mean(d)),"wilcoxon_p":float(wilcoxon(d).pvalue),"graph":stats(g)})
 # Find multiple distinct connected 8-edge removals among the 24 least influential edges.
 low=[e for _,e in costs[:24]];rng=np.random.default_rng(24024);alts=[]
 for j in range(40):
  chosen=rng.choice(len(low),size=8,replace=False);rem={low[i] for i in chosen};g=[e for e in BASE if e not in rem];A=adj(g);v=[]
  for t,C,s in test:
   p=initial(22000+100*t+10*int(C*10)+s,t);r=sim(p,adj(BASE),C);v.append(score(r,sim(p,A,C)))
  alts.append({"mean":float(np.mean(v)),"min":float(np.min(v)),"removed_edges":[list(e) for e in sorted(rem)],"graph":stats(g)})
 alts.sort(key=lambda x:x["mean"],reverse=True)
 return {"experiment":"OMEGA-LIGHT-MINIMAL-STRUCTURE-024","random_pruning":random_summary,"ranked_pruning_heldout":selected,"multiple_8_edge_alternatives":{"tested":40,"best_five":alts[:5]},"protocol":{"train_cases":32,"heldout_cases":32,"random_controls_per_case":30,"model":"2D periodic DNLS 8x8, gamma=.25, dt=.01, RK4"}}
if __name__=="__main__":print(json.dumps(run(),indent=2))
