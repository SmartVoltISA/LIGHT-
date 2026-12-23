"""Ω-LIGHT-020: degree-preserving edge substitution in a 2D DNLS toy model."""
import numpy as np, json
N,DT,GAMMA=64,.01,.25
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8) for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
A0=np.zeros((N,N))
for u,v in BASE:A0[u,v]=A0[v,u]=1.
def initial(seed):
 r=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8];a=np.exp(-((x-2)**2+(y-2.5)**2)/2);b=.75*np.exp(-((x-5.5)**2+(y-5)**2)/3);return ((.18+.7*a+.55*b)*np.exp(1j*r.normal(0,.03,(8,8)))).ravel()
def rhs(p,A):return 1j*(A@p+GAMMA*np.abs(p)**2*p)
def evolve(p,A,n):
 z=p.copy()
 for _ in range(n):
  k1=rhs(z,A);k2=rhs(z+DT*k1/2,A);k3=rhs(z+DT*k2/2,A);k4=rhs(z+DT*k3,A);z+=DT*(k1+2*k2+2*k3+k4)/6
 return z
def corr(x,y):
 x=x-x.mean();y=y-y.mean();d=np.sqrt((x@x)*(y@y));return float(abs(x@y/d)) if d else 0.
def history(seed):
 p=initial(seed);h=[]
 for _ in range(81):h.append(np.abs(p)**2);p=evolve(p,A0,1)
 h=np.asarray(h);s=[]
 for u,v in BASE:
  co=corr(h[:,u],h[:,v]);lag=.5*(corr(h[:-1,u],h[1:,v])+corr(h[:-1,v],h[1:,u]));s.append((.5*co+.5*lag,(u,v)))
 return h,sorted(s,reverse=True)
def swap(edges,e1,e2,ori=0):
 u,v=e1;a,b=e2;new=[tuple(sorted(z)) for z in (((u,b),(a,v)) if ori==0 else ((u,a),(b,v)))];s=set(edges);s.discard(e1);s.discard(e2)
 if new[0]==new[1] or any(z[0]==z[1] or z in s for z in new):return None
 s.update(new);return sorted(s),new
def adj(edges):
 A=np.zeros((N,N))
 for u,v in edges:A[u,v]=A[v,u]=1.
 return A
def run(seed,steps):
 h,r=history(seed);target=r[0][1];p=initial(seed);base=evolve(p,A0,steps);Ar=A0.copy();u,v=target;Ar[u,v]=Ar[v,u]=0;removed=evolve(p,Ar,steps);rng=np.random.default_rng(202600+seed);cand=[]
 for _ in range(300):
  other=BASE[int(rng.integers(len(BASE)))]
  if other==target:continue
  for ori in (0,1):
   q=swap(BASE,target,other,ori)
   if q:
    g,added=q;cand.append((np.mean([corr(h[:,a],h[:,b]) for a,b in added]),g))
 cand.sort(key=lambda z:z[0],reverse=True);best=cand[0][1];random=cand[int(rng.integers(len(cand)))][1]
 g2=best
 for _ in range(300):
  e1=g2[int(rng.integers(len(g2)))];e2=g2[int(rng.integers(len(g2)))]
  if e1==e2 or target in (e1,e2):continue
  q=swap(g2,e1,e2,int(rng.integers(2)))
  if q:g2=q[0];break
 ref=np.abs(base)**2
 return {"seed":seed,"target":target,"remove":corr(ref,np.abs(removed)**2),"best_single":corr(ref,np.abs(evolve(p,adj(best),steps))**2),"random_single":corr(ref,np.abs(evolve(p,adj(random),steps))**2),"two_swap":corr(ref,np.abs(evolve(p,adj(g2),steps))**2)}
if __name__=='__main__':print(json.dumps({'steps30':[run(s,30) for s in range(8)],'steps60':[run(s,60) for s in range(16)]},indent=2))