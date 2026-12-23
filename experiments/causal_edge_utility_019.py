"""OMEGA-LIGHT-CAUSAL-EDGE-UTILITY-019. NumPy-only reproducible ablation/restoration experiment."""
import json, numpy as np
N=64; DT=.01; GAMMA=.25
SEEDS=range(12)
GROUPS=("low_predictive","random","high_predictive")
def lattice_edges():
 e=set()
 for y in range(8):
  for x in range(8):
   u=y*8+x
   e.add(tuple(sorted((u,y*8+(x+1)%8))))
   e.add(tuple(sorted((u,((y+1)%8)*8+x))))
 return sorted(e)
BASE=lattice_edges()
def initial(seed):
 r=np.random.default_rng(19000+seed); yy,xx=np.mgrid[0:8,0:8]
 a=.22+np.exp(-((xx-2)**2+(yy-2)**2)/2.5)+.8*np.exp(-((xx-5.5)**2+(yy-5)**2)/3.2)
 return a.ravel()*np.exp(1j*r.normal(0,.05,64))
def adjacency(edges):
 a=np.zeros((64,64))
 for u,v in edges:a[u,v]=a[v,u]=1.
 return a
def evolve(z,a,n):
 z=z.copy()
 def f(q):return -1j*(a@q+.25*np.abs(q)**2*q)
 for _ in range(n):
  k1=f(z);k2=f(z+.01*k1/2);k3=f(z+.01*k2/2);k4=f(z+.01*k3)
  z+=.01*(k1+2*k2+2*k3+k4)/6
 return z
def ac(v):
 q=v.reshape(8,8)-v.mean(); f=np.fft.fft2(q); c=np.fft.ifft2(np.abs(f)**2).real
 return c/(c[0,0]+1e-15)
def metrics(z,ref):
 i=np.abs(z)**2; r=np.abs(ref)**2
 return float(np.corrcoef(i,r)[0,1]),float(np.corrcoef(ac(i).ravel()[1:],ac(r).ravel()[1:])[0,1])
def edge_scores(formed):
 z=formed.copy(); a=adjacency(BASE); h=[]
 for _ in range(101):z=evolve(z,a,1);h.append(z.copy())
 I=np.abs(np.asarray(h))**2; d=np.diff(I,axis=0); co=np.corrcoef(d.T)
 X=I[:-1];Y=I[1:];X=(X-X.mean(0))/(X.std(0)+1e-12);Y=(Y-Y.mean(0))/(Y.std(0)+1e-12)
 pred=(X.T@Y)/len(X); u=.5*np.maximum((pred+pred.T)/2,0)+.5*np.maximum(co,0)
 return np.array([u[x,y] for x,y in BASE])
def select(seed,scores,n=8):
 order=np.argsort(scores); low=order[:n];high=order[-n:]
 pool=np.array([i for i in range(128) if i not in set(low)|set(high)])
 return {"low_predictive":low,"random":np.random.default_rng(191000+seed).choice(pool,n,False),"high_predictive":high}
def trial(formed,ix,dur):
 edge=BASE[int(ix)]; A=adjacency(BASE); de=BASE.copy();de.remove(edge)
 zd=evolve(formed,adjacency(de),dur); zi=evolve(formed,A,dur); dc=metrics(zd,zi)
 zr=evolve(zd,A,dur); ir=evolve(formed,A,2*dur); rc=metrics(zr,ir)
 n0=float(np.vdot(formed,formed).real)
 drift=max(abs(float(np.vdot(zd,zd).real)-n0)/n0,abs(float(np.vdot(zr,zr).real)-n0)/n0)
 return {"causal_damage":1-dc[0],"damage_spatial_corr":dc[1],"post_restore_residual":1-rc[0],
 "recovery_spatial_corr":rc[1],"norm_drift":drift}
def main():
 formed={s:evolve(initial(s),adjacency(BASE),300) for s in SEEDS}; rows=[]; sens=[]
 for s in SEEDS:
  scores=edge_scores(formed[s]); groups=select(s,scores)
  for g,ids in groups.items():
   for ix in ids:
    rows.append({"seed":s,"group":g,"edge":list(BASE[int(ix)]),"utility":float(scores[ix]),**trial(formed[s],ix,30)})
   for ix in ids[:6]:
    for dur in (10,60):sens.append({"seed":s,"group":g,"duration":dur,**trial(formed[s],ix,dur)})
 out={"experiment":"OMEGA-LIGHT-CAUSAL-EDGE-UTILITY-019","primary_rows":rows,"duration_sensitivity_rows":sens}
 print(json.dumps(out,indent=2))
if __name__=="__main__":main()
