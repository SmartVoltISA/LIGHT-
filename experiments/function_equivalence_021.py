"""Ω-LIGHT-021: search degree-preserving alternative motifs for dynamical equivalence."""
import numpy as np
N,DT,GAMMA=64,.01,.25
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8) for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
A0=np.zeros((N,N))
for u,v in BASE:A0[u,v]=A0[v,u]=1.
def initial(seed):
 r=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
 a=np.exp(-((x-2.)**2+(y-2.5)**2)/2.);b=.75*np.exp(-((x-5.5)**2+(y-5.)**2)/3.)
 return ((.18+.7*a+.55*b)*np.exp(1j*r.normal(0,.03,(8,8)))).ravel()
def rhs(p,A):return 1j*(A@p+GAMMA*np.abs(p)**2*p)
def evolve_snap(p,A,steps=(20,40,60)):
 z=p.copy();out=[];targets=set(steps)
 for k in range(1,max(steps)+1):
  k1=rhs(z,A);k2=rhs(z+DT*k1/2,A);k3=rhs(z+DT*k2/2,A);k4=rhs(z+DT*k3,A);z+=DT*(k1+2*k2+2*k3+k4)/6
  if k in targets:out.append(z.copy())
 return out
def dcorr(a,b):
 a=a-a.mean();b=b-b.mean();d=np.linalg.norm(a)*np.linalg.norm(b)
 return float(abs(np.vdot(a,b))/d) if d else 0.
def state_score(refs,cand):
 vals=[]
 for r,c in zip(refs,cand):
  density=dcorr(np.abs(r)**2,np.abs(c)**2)
  overlap=abs(np.vdot(r,c))/(np.linalg.norm(r)*np.linalg.norm(c))
  vals.append(.5*density+.5*overlap)
 return float(np.mean(vals))
def adjacency(edges):
 A=np.zeros((N,N))
 for u,v in edges:A[u,v]=A[v,u]=1.
 return A
def do_swap(edges,rng):
 es=list(edges)
 for _ in range(200):
  i,j=rng.choice(len(es),2,replace=False);e1,e2=es[i],es[j];u,v=e1;a,b=e2
  new=[tuple(sorted(z)) for z in (((u,b),(a,v)) if rng.integers(2) else ((u,a),(b,v)))]
  s=set(edges);s.remove(e1);s.remove(e2)
  if set(new)=={e1,e2}:continue
  if new[0]!=new[1] and all(z[0]!=z[1] and z not in s for z in new):
   s.update(new);return sorted(s)
 return None
def mutate(k,seed):
 rng=np.random.default_rng(seed);g=list(BASE);done=0
 for _ in range(k):
  q=do_swap(g,rng)
  if q is not None:g=q;done+=1
 return g,done
def graph_score(g,seeds,refs,steps=(20,40,60)):
 A=adjacency(g)
 return float(np.mean([state_score(refs[i],evolve_snap(initial(s),A,steps)) for i,s in enumerate(seeds)]))
def degree_preserved(g):
 return len(g)==128 and np.all(np.bincount(np.asarray(g).ravel(),minlength=64)==4)
