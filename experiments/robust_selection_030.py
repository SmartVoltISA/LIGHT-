"""OMEGA-LIGHT-ROBUST-SELECTION-030
Reproducible robust-selection test on a fixed 20-graph candidate pool.
Run: python experiments/robust_selection_030.py
Requires numpy.
"""
import json
import numpy as np
N=64; DT=.01; BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8) for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
def adj(edges):
 a=np.zeros((64,64))
 for u,v in edges:a[u,v]=a[v,u]=1.
 return a
def init(seed,t,training=False):
 rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
 if training:
  if t==0:amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
  elif t==1:amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
  elif t==2:amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
  else:amp=.16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7
 else:
  if t==0:
   r=np.sqrt((x-3.5)**2+(y-3.5)**2);amp=.18+.65*np.exp(-((r-2.1)**2)/.55)
  elif t==1:amp=.2+.5*np.exp(-((x-y-1.2)**2)/1.)+.25*np.exp(-((x+y-8)**2)/1.4)
  elif t==2:amp=.2+.22*(1+np.sin(np.pi*x/2))*(1+np.cos(np.pi*y/2))/4
  else:amp=.15+.45*np.exp(-((x-1)**2+(y-5)**2)/.7)+.38*np.exp(-((x-4)**2+(y-2)**2)/.6)+.4*np.exp(-((x-6)**2+(y-6)**2)/.8)
 return (amp*np.exp(1j*rng.normal(0,.03 if training else .05,(8,8)))).ravel()
def integrate(p,A,C,gamma):
 z=p.copy();out={}
 def f(q):return 1j*(C*(A@q)+gamma*np.abs(q)**2*q)
 for k in range(1,201):
  a=f(z);b=f(z+DT*a/2);c=f(z+DT*b/2);d=f(z+DT*c)
  z+=DT*(a+2*b+2*c+d)/6
  if k in (30,100,200):out[k]=z.copy()
 return out
def score(a,b):
 x=np.abs(a)**2;y=np.abs(b)**2;x-=x.mean();y-=y.mean();den=np.linalg.norm(x)*np.linalg.norm(y)
 corr=abs(x@y)/den if den>1e-14 else 1.
 ov=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b))
 return .5*(corr+ov)
def scores(ref,got):return [score(ref[h],got[h]) for h in (30,100,200)]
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
 A=adj(edges);seen={0};st=[0]
 while st:
  u=st.pop()
  for v in np.flatnonzero(A[u]):
   if int(v) not in seen:seen.add(int(v));st.append(int(v))
 return len(seen)==64
def main():
 A0=adj(BASE);rng=np.random.default_rng(29029);pool=[]
 for _ in range(20):
  g=BASE.copy()
  for _ in range(4):g=swap(g,rng)
  if connected(g):pool.append(g)
 train=[]
 for t in range(4):
  for C in (.7,1.4):
   p=init(61000+100*t+int(C*10),t,True);train.append((p,integrate(p,A0,C,.25),C,.25))
 test=[]
 for t in range(4):
  for gamma in (.15,.35):
   for C in (.5,1.8):
    for s in range(3):
     p=init(72000+1000*t+int(gamma*100)+int(C*10)+s,t,False)
     test.append((p,integrate(p,A0,C,gamma),C,gamma))
 def matrix(cases):
  out=[]
  for g in pool:
   A=adj(g);rows=[]
   for p,ref,C,ga in cases:rows.append(scores(ref,integrate(p,A,C,ga)))
   out.append(rows)
  return np.asarray(out)
 tr=matrix(train);te=matrix(test)
 means=tr.mean(axis=1);worst=tr.min(axis=(1,2));q10=np.quantile(tr.reshape(20,-1),.10,axis=1);sd=tr.reshape(20,-1).std(axis=1,ddof=1)
 ids={"mean":int(np.argmax(means.mean(axis=1))),"worst_case":int(np.argmax(worst)),
      "robust_compromise":int(np.argmax(q10-.25*sd+.10*means.mean(axis=1)))}
 details={}
 for label,i in ids.items():
  x=te[i];details[label]={"candidate":i,"mean_by_horizon":dict(zip(("30","100","200"),map(float,x.mean(axis=0)))),
   "min_by_horizon":dict(zip(("30","100","200"),map(float,x.min(axis=0)))),
   "q10_all":float(np.quantile(x,.1)),"minimum_all":float(x.min()),"sd_all":float(x.std(ddof=1))}
 tq=np.quantile(te.reshape(20,-1),.1,axis=1);tm=te.min(axis=(1,2));tmean=te.mean(axis=(1,2))
 return {"experiment":"OMEGA-LIGHT-ROBUST-SELECTION-030","candidate_count":len(pool),"train_cases":len(train),"test_cases":len(test),
  "same_candidate_pool_for_all_methods":True,"selection_indices":ids,"heldout_selected":details,
  "train_test_rank_correlations":{"q10":float(np.corrcoef(q10,tq)[0,1]),"worst":float(np.corrcoef(worst,tm)[0,1]),"mean":float(np.corrcoef(means.mean(axis=1),tmean)[0,1])},
  "test_best_by_q10_candidate":int(np.argmax(tq)),"test_best_by_min_candidate":int(np.argmax(tm)),
  "test_best_q10":float(tq.max()),"test_best_min":float(tm.max()),
  "limits":"20 candidates from one seeded pool; 8 training and 48 held-out cases; four held-out spatial families, two gamma values and two coupling values. Test results are not used for selection. Finite search, toy DNLS model."}
if __name__=="__main__":print(json.dumps(main(),indent=2))
