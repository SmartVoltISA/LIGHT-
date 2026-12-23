"""Ω-LIGHT-022: robustness of an alternative topology across spatial states, perturbations and coupling."""
import json, numpy as np
N,DT,GAMMA=64,.01,.25
BASE=sorted({tuple(sorted((y*8+x,v))) for y in range(8) for x in range(8) for v in (y*8+(x+1)%8,((y+1)%8)*8+x)})
ALT=[e for e in BASE if e not in {(3,4),(48,49)}]+[(3,49),(4,48)]
def adjacency(edges):
 A=np.zeros((N,N))
 for u,v in edges:A[u,v]=A[v,u]=1.
 return A
A0,A1=adjacency(BASE),adjacency(ALT)
def initial(seed,template,perturb):
 rng=np.random.default_rng(seed);y,x=np.mgrid[0:8,0:8]
 if template==0:amp=.18+.7*np.exp(-((x-2)**2+(y-2.5)**2)/2)+.55*np.exp(-((x-5.5)**2+(y-5)**2)/3)
 elif template==1:amp=.15+.85*np.exp(-((x-4)**2+(y-3.5)**2)/1.3)
 elif template==2:amp=.2+.25*(np.sin(2*np.pi*x/8)**2+np.cos(2*np.pi*y/8)**2)
 p=amp*np.exp(1j*rng.normal(0,.03,(8,8)))
 if perturb==1:p[1:3,5:7]*=.55
 elif perturb==2:p[4:6,1:3]*=np.exp(1j*1.2)
 elif perturb==3:p*=np.exp(1j*rng.normal(0,.15,(8,8)))
 return p.ravel()
def evolve(p,A,C):
 z=p.copy();out={}
 def rhs(q):return 1j*(C*(A@q)+GAMMA*np.abs(q)**2*q)
 for k in range(1,121):
  k1=rhs(z);k2=rhs(z+DT*k1/2);k3=rhs(z+DT*k2/2);k4=rhs(z+DT*k3);z+=DT*(k1+2*k2+2*k3+k4)/6
  if k in (30,60,120):out[k]=z.copy()
 return out
def score(a,b):
 x=np.abs(a)**2;y=np.abs(b)**2;x-=x.mean();y-=y.mean();d=np.linalg.norm(x)*np.linalg.norm(y)
 dc=abs(x@y)/d if d else 1.;ov=abs(np.vdot(a,b))/(np.linalg.norm(a)*np.linalg.norm(b))
 return float(.5*(dc+ov))
def run():
 out=[]
 for t in range(3):
  for ptype in range(4):
   for c in (.5,1.,2.):
    for seed in range(8):
     p=initial(seed+100*t+1000*ptype,t,ptype);a=evolve(p,A0,c);b=evolve(p,A1,c)
     for step in (30,60,120):out.append(dict(template=t,perturb=ptype,coupling=c,seed=seed,step=step,score=score(a[step],b[step])))
 return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
