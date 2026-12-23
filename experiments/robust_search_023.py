"""OMEGA-LIGHT-ROBUST-023: multi-family topology search and held-out validation. Requires NumPy/SciPy."""
import json,numpy as np
from scipy.sparse import csr_matrix
from scipy.stats import wilcoxon
N,DT,GAMMA=64,.01,.25
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8) for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
def Aof(es):
 r=[];c=[]
 for u,v in es:r.extend((u,v));c.extend((v,u))
 return csr_matrix((np.ones(len(r)),(r,c)),shape=(N,N))
def mutate(edges,k,rng):
 g=list(edges);done=0
 for _ in range(k):
  ok=False
  for _ in range(300):
   i,j=rng.choice(len(g),2,replace=False);u,v=g[i];a,b=g[j];new=[tuple(sorted(z)) for z in (((u,b),(a,v)) if rng.integers(2) else ((u,a),(b,v)))];s=set(g);s.remove(g[i]);s.remove(g[j])
   if new[0]!=new[1] and all(z[0]!=z[1] and z not in s for z in new):s.update(new);g=sorted(s);done+=1;ok=True;break
  if not ok:break
 return g,done
def initial(seed,t,p):
 rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
 if t==0:amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
 elif t==1:amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
 elif t==2:amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
 else:amp=.16+.32*np.exp(-((x-1)**2+(y-1)**2)/.8)+.45*np.exp(-((x-6)**2+(y-6)**2)/1.2)+.12*x/7
 z=amp*np.exp(1j*rng.normal(0,.03,(8,8)))
 if p==1:z[1:3,5:7]*=.55
 elif p==2:z[4:6,1:3]*=np.exp(1j*1.2)
 elif p==3:z*=np.exp(1j*rng.normal(0,.15,(8,8)))
 return z.ravel().astype(np.complex128)
def sim(p,A,C,n,snaps):
 z=p.copy();out={}
 def f(q):return 1j*(C*(A@q)+GAMMA*np.abs(q)**2*q)
 for k in range(1,n+1):
  a=f(z);b=f(z+DT*a/2);c=f(z+DT*b/2);d=f(z+DT*c);z+=DT*(a+2*b+2*c+d)/6
  if k in snaps:out[k]=z.copy()
 return out
def score(ref,cand,snaps):
 v=[]
 for k in snaps:
  a,b=ref[k],cand[k];x=np.abs(a)**2;y=np.abs(b)**2;x=x-x.mean();y=y-y.mean();den=np.linalg.norm(x)*np.linalg.norm(y);dc=abs(x@y)/den if den else 1.;ov=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b));v.append(.5*(dc+ov))
 return float(np.mean(v))
def agg(v):
 a=np.asarray(v,float);return dict(n=int(a.size),mean=float(a.mean()),median=float(np.median(a)),sd=float(a.std(ddof=1)),min=float(a.min()),max=float(a.max()),fraction_ge_0_99=float(np.mean(a>=.99)))
def run():
 tr=[(t,p,s,c) for t in range(4) for p in range(4) for s in (0,1) for c in (.7,1.4)];refs=[]
 for t,p,s,c in tr:
  x=initial(5000+100*t+10*p+s,t,p);refs.append((x,c,sim(x,Aof(BASE),c,60,(20,40,60))))
 rng=np.random.default_rng(23023);pool=[]
 for k in (1,2,4):
  for _ in range(24):
   g,n=mutate(BASE,k,rng)
   if n==k:pool.append((k,g))
 scored=[]
 for k,g in pool:
  A=Aof(g);v=[score(r,sim(x,A,c,60,(20,40,60)),(20,40,60)) for x,c,r in refs];scored.append((np.mean(v),np.min(v),k,g))
 best=max(scored,key=lambda z:z[0]);AB=Aof(best[3]);tests=[(t,p,s,c) for t in range(4) for p in range(4) for s in (2,3) for c in (.7,1.4)]
 bs=[];rs=[];ls=[];lr=[];rng=np.random.default_rng(23024)
 for t,p,s,c in tests:
  x=initial(7000+100*t+10*p+s,t,p);r=sim(x,Aof(BASE),c,60,(20,40,60));bs.append(score(r,sim(x,AB,c,60,(20,40,60)),(20,40,60)))
  vv=[]
  for _ in range(20):
   g,_=mutate(BASE,1,np.random.default_rng(int(rng.integers(1,2**31-1))));vv.append(score(r,sim(x,Aof(g),c,60,(20,40,60)),(20,40,60)))
  rs.append(float(np.median(vv)));rl=sim(x,Aof(BASE),c,120,(40,80,120));ls.append(score(rl,sim(x,AB,c,120,(40,80,120)),(40,80,120)));vv=[]
  for _ in range(8):
   g,_=mutate(BASE,1,np.random.default_rng(int(rng.integers(1,2**31-1))));vv.append(score(rl,sim(x,Aof(g),c,120,(40,80,120)),(40,80,120)))
  lr.append(float(np.median(vv)))
 d=np.array(bs)-rs;dl=np.array(ls)-lr
 return dict(candidate_count=len(pool),train_mean=float(best[0]),train_min=float(best[1]),swap_count=best[2],changed_edges=sorted(set(BASE)^set(best[3])),degree_preserved=bool(np.all(np.bincount(np.asarray(best[3]).ravel(),minlength=64)==4)),heldout=agg(bs),random_control_medians=agg(rs),paired_difference=float(d.mean()),wins=int((d>0).sum()),wilcoxon_p=float(wilcoxon(d).pvalue),long_horizon=agg(ls),long_random_medians=agg(lr),long_difference=float(dl.mean()),long_wins=int((dl>0).sum()),long_wilcoxon_p=float(wilcoxon(dl).pvalue))
if __name__=='__main__':print(json.dumps(run(),indent=2))
