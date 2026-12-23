"""Ω-LIGHT-017: blind recovery mechanisms in a DNLS network."""
import numpy as np
N=64; DT=.01; GAMMA=.25; C=1.; MODES=["damaged","random","local","memory","global","multilevel"]
def base_edges():
 e=set()
 for y in range(8):
  for x in range(8):
   u=y*8+x;e.add(tuple(sorted((u,y*8+(x+1)%8))));e.add(tuple(sorted((u,((y+1)%8)*8+x))))
 return sorted(e)
BASE=base_edges()
def init(seed):
 r=np.random.default_rng(17000+seed);yy,xx=np.mgrid[0:8,0:8]
 a=.22+np.exp(-((xx-2)**2+(yy-2)**2)/2.5)+.8*np.exp(-((xx-5.5)**2+(yy-5)**2)/3.2)
 return a.ravel()*np.exp(1j*r.normal(0,.05,N))
def adj(es):
 a=np.zeros((N,N))
 for u,v in es:a[u,v]=a[v,u]=1
 return a
def ev(z,es,n):
 a=adj(es)
 def f(q):return -1j*(C*a@q+GAMMA*np.abs(q)**2*q)
 for _ in range(n):
  k1=f(z);k2=f(z+DT*k1/2);k3=f(z+DT*k2/2);k4=f(z+DT*k3);z=z+DT*(k1+2*k2+2*k3+k4)/6
 return z
def swap(es,r):
 a=list(es);i,j=r.choice(len(a),2,replace=False);(u,v),(w,x)=a[i],a[j]
 if len({u,v,w,x})<4:return None
 p=((u,w),(v,x)) if r.integers(2) else ((u,x),(v,w));p=tuple(tuple(sorted(q)) for q in p);s=set(es)
 if p[0]==p[1] or p[0] in s or p[1] in s:return None
 s.remove(a[i]);s.remove(a[j]);s.update(p);return sorted(s),p
def affinity(h):
 d=np.diff(np.abs(h)**2,axis=0);d-=d.mean(0);n=np.sqrt((d*d).sum(0))
 return np.clip((d.T@d)/np.maximum(np.outer(n,n),1e-12),-1,1)
def mismatch(es,I):return float(np.mean([abs(I[u]-I[v]) for u,v in es]))
def spatial(z):
 I=np.abs(z)**2;v=I.reshape(8,8)-I.mean();a=np.fft.ifft2(abs(np.fft.fft2(v))**2).real;a/=a[0,0]+1e-15
 return [float(a[0,1]),float(a[1,0]),float(a[1,1]),float(a[0,2]),float(a[2,0])]
def compare(z,b):
 x=np.abs(z)**2;y=np.abs(b)**2;pr=lambda q:float(q.sum()**2/(q@q))
 bins=np.linspace(0,max(x.max(),y.max(),1e-9)*1.000001,13);hx=np.histogram(x,bins)[0];hy=np.histogram(y,bins)[0]
 return {"state_corr":float(np.corrcoef(x,y)[0,1]),"pr_abs_error":abs(pr(x)-pr(y)),
 "spatial_autocorr_corr":float(np.corrcoef(spatial(z),spatial(b))[0,1]),
 "hist_similarity":float(1-abs(hx-hy).sum()/(hx.sum()+1e-12)),"pr":pr(x)}
def run(seed,mode,swaps=24,candidates=40):
 r=np.random.default_rng(900000+seed*100+sum(map(ord,mode)));dr=np.random.default_rng(333000+seed)
 zb=ev(init(seed),BASE,250);history=[];zz=init(seed)
 # Recreate pre-damage history for temporal affinity.
 a=adj(BASE)
 def f(q):return -1j*(C*a@q+GAMMA*np.abs(q)**2*q)
 for _ in range(250):
  k1=f(zz);k2=f(zz+DT*k1/2);k3=f(zz+DT*k2/2);k4=f(zz+DT*k3);zz=zz+DT*(k1+2*k2+2*k3+k4)/6;history.append(zz.copy())
 mem=affinity(np.asarray(history[-81:]));target=mismatch(BASE,np.abs(zb)**2);es=BASE.copy()
 for _ in range(12):
  q=swap(es,dr);t=0
  while q is None and t<100:q=swap(es,dr);t+=1
  if q is not None:es=q[0]
 z=ev(zb,es,100);accepted=0
 for _ in range(swaps):
  I=np.abs(z)**2;best=None;bs=None
  for __ in range(candidates):
   q=swap(es,r)
   if q is None:continue
   ne,p=q;(u,v),(w,x)=p
   local=-(abs(I[u]-I[v])+abs(I[w]-I[x]))/2;memory=(mem[u,v]+mem[w,x])/2
   glob=-abs(mismatch(ne,I)-target)/max(target,1e-8)
   score={"random":r.random(),"local":local,"memory":memory,"global":glob,
    "multilevel":.4*local/(I.std()+1e-9)+.3*memory+.3*glob}.get(mode,0.)
   if bs is None or score>bs:best,bs=ne,score
  if mode!="damaged":es=best;accepted+=1
  z=ev(z,es,15)
 return z,es,zb,accepted
