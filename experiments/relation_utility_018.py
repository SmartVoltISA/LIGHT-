"""Ω-LIGHT-018: blind relation-utility recovery experiment; NumPy only."""
import json
import numpy as np
N=64; DT=.01; GAMMA=.25; C=1.
MODES=("damaged","random","local","co_memory","utility_memory","anti_utility")
def base_edges():
 e=set()
 for y in range(8):
  for x in range(8):
   u=y*8+x
   e.add(tuple(sorted((u,y*8+(x+1)%8))))
   e.add(tuple(sorted((u,((y+1)%8)*8+x))))
 return sorted(e)
BASE=base_edges()
def init(seed):
 r=np.random.default_rng(18100+seed); yy,xx=np.mgrid[0:8,0:8]
 a=.22+np.exp(-((xx-2)**2+(yy-2)**2)/2.5)+.8*np.exp(-((xx-5.5)**2+(yy-5)**2)/3.2)
 return a.ravel()*np.exp(1j*r.normal(0,.05,N))
def evolve(z,es,n,record=False):
 nb=[[] for _ in range(N)]
 for u,v in es: nb[u].append(v); nb[v].append(u)
 if not all(len(q)==4 for q in nb): raise ValueError("degree changed")
 nb=np.asarray(nb)
 def f(q): return -1j*(C*np.sum(q[nb],axis=1)+GAMMA*np.abs(q)**2*q)
 h=[]
 for _ in range(n):
  k1=f(z); k2=f(z+DT*k1/2); k3=f(z+DT*k2/2); k4=f(z+DT*k3)
  z=z+DT*(k1+2*k2+2*k3+k4)/6
  if record:h.append(z.copy())
 return z,np.asarray(h) if record else None
def propose(es,r):
 a=list(es); i,j=r.choice(len(a),2,replace=False); (u,v),(w,x)=a[i],a[j]
 if len({u,v,w,x})<4:return None
 p=((u,w),(v,x)) if r.integers(2)==0 else ((u,x),(v,w))
 p=tuple(tuple(sorted(q)) for q in p); s=set(es)
 if p[0]==p[1] or p[0] in s or p[1] in s:return None
 s.remove(a[i]);s.remove(a[j]);s.update(p);return sorted(s),p
def corrmat(x):
 x=x-x.mean(0,keepdims=True); n=np.sqrt((x*x).sum(0))
 return (x.T@x)/np.maximum(np.outer(n,n),1e-12)
def learn(hist):
 I=np.abs(hist)**2; X=I[:-1]; Y=I[1:]
 X=(X-X.mean(0))/(X.std(0)+1e-9); Y=(Y-Y.mean(0))/(Y.std(0)+1e-9)
 pred=(X.T@Y)/len(X); sym=(pred+pred.T)/2
 co=corrmat(np.diff(I,axis=0))
 utility=.75*np.maximum(sym,0)+.25*np.maximum(co,0); np.fill_diagonal(utility,0)
 return utility,co
def damage(seed,z):
 r=np.random.default_rng(28000+seed); es=BASE.copy()
 for _ in range(12):
  q=propose(es,r); tries=0
  while q is None and tries<100:q=propose(es,r);tries+=1
  if q is None:raise RuntimeError("damage failed")
  es=q[0]
 zd,_=evolve(z,es,100);return es,zd
def pr(a):return float(a.sum()**2/(a@a))
def ac(z):
 q=np.abs(z).reshape(8,8)**2; q=q-q.mean()
 a=np.fft.ifft2(abs(np.fft.fft2(q))**2).real
 return a/(a[0,0]+1e-15)
def metrics(z,ref):
 I=np.abs(z)**2; R=np.abs(ref)**2; a=ac(z); b=ac(ref)
 return {"state_corr":float(np.corrcoef(I,R)[0,1]),
 "spatial_corr":float(np.corrcoef(a.ravel()[1:9],b.ravel()[1:9])[0,1]),
 "pr_abs_error":abs(pr(I)-pr(R))}
def run(seed,mode,candidates=25,swaps=16,steps=10):
 zb,h=evolve(init(seed),BASE,180,True); utility,co=learn(h[-81:])
 es,z=damage(seed,zb); ref,_=evolve(zb,BASE,100+swaps*steps)
 r=np.random.default_rng(38000+seed*100+sum(map(ord,mode))); accepted=0
 for _ in range(swaps):
  if mode!="damaged":
   I=np.abs(z)**2; best=bs=None
   for __ in range(candidates):
    q=propose(es,r)
    if q is None:continue
    ne,p=q; (u,v),(w,x)=p
    if mode=="random": score=r.random()
    elif mode=="local":score=-(abs(I[u]-I[v])+abs(I[w]-I[x]))/2
    elif mode=="co_memory":score=(co[u,v]+co[w,x])/2
    elif mode=="utility_memory":score=(utility[u,v]+utility[w,x])/2
    elif mode=="anti_utility":score=-(utility[u,v]+utility[w,x])/2
    else:raise ValueError(mode)
    if bs is None or score>bs:best,bs=ne,score
   if best is None:raise RuntimeError("no candidate")
   es=best;accepted+=1
  z,_=evolve(z,es,steps)
 deg=np.bincount(np.asarray(es).ravel(),minlength=N)
 return {"seed":seed,"mode":mode,**metrics(z,ref),
 "relative_norm_drift":float(abs(np.vdot(z,z).real-np.vdot(damage(seed,zb)[1],damage(seed,zb)[1]).real)/np.vdot(z,z).real),
 "edge_count":len(es),"degree_sequence_preserved":bool(np.all(deg==4)),"accepted_swaps":accepted}
def main():
 rows=[run(s,m) for s in range(8) for m in MODES]
 print(json.dumps(rows,indent=2))
if __name__=="__main__":main()
