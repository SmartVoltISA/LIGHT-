"""Ω-LIGHT-012: distinguish state memory, spatial organization and coarse statistics."""
import numpy as np, json
SIDE=8; N=64; GAMMA=.25; DT=.01
FORM,DAMAGE,RECOVER=400,240,240
LEVELS=(0,1,2,4,8,16,32)
def base_edges():
 e=set()
 for x in range(8):
  for y in range(8):
   u=x*8+y
   for v in (((x+1)%8)*8+y,x*8+(y+1)%8):e.add(tuple(sorted((u,v))))
 return sorted(e)
def adjacency(edges):
 a=np.zeros((64,64))
 for u,v in edges:a[u,v]=a[v,u]=1.
 return a
def rhs(z,a):return 1j*(a@z+GAMMA*np.abs(z)**2*z)
def evolve(z,a,n):
 z=z.copy()
 for _ in range(n):
  k1=rhs(z,a);k2=rhs(z+.005*k1,a);k3=rhs(z+.005*k2,a);k4=rhs(z+.01*k3,a)
  z+=.01*(k1+2*k2+2*k3+k4)/6
 return z
def rewire(edges,rng,k):
 c=list(edges);s=set(c);accepted=tries=0
 while accepted<k and tries<k*50+200:
  tries+=1;i,j=rng.choice(len(c),2,replace=False);a,b=c[i];d,f=c[j]
  if len({a,b,d,f})<4:continue
  if rng.random()<.5:q,w=tuple(sorted((a,f))),tuple(sorted((d,b)))
  else:q,w=tuple(sorted((a,d))),tuple(sorted((b,f)))
  if q==w or q in s or w in s:continue
  s.remove(c[i]);s.remove(c[j]);s.update((q,w));c[i],c[j]=q,w;accepted+=1
 return sorted(c),accepted
def histogram_similarity(x,y):
 lo=min(x.min(),y.min());hi=max(x.max(),y.max())
 if hi-lo<1e-15:return 1.
 p=np.histogram(x,20,(lo,hi))[0].astype(float);q=np.histogram(y,20,(lo,hi))[0].astype(float)
 p/=p.sum();q/=q.sum();m=(p+q)/2
 def kl(a,b):
  z=a>0;return float(np.sum(a[z]*np.log2(a[z]/b[z])))
 return float(1-(kl(p,m)+kl(q,m))/2)
def autocorr(x):
 v=x.reshape(8,8).copy();v-=v.mean();f=np.fft.fft2(v);a=np.fft.ifft2(abs(f)**2).real
 return a/(a[0,0]+1e-15)
def spatial_similarity(x,y):
 a=autocorr(x).ravel()[1:];b=autocorr(y).ravel()[1:]
 return float(np.corrcoef(a,b)[0,1]) if a.std()>1e-12 and b.std()>1e-12 else 1.
def ranks(x):
 o=np.argsort(x);r=np.empty(64);r[o]=np.arange(64);return r
def overlap(x,y,high):
 k=8;ix=set(np.argsort(x)[-k:] if high else np.argsort(x)[:k]);iy=set(np.argsort(y)[-k:] if high else np.argsort(y)[:k])
 return len(ix&iy)/len(ix|iy)
def initial(seed):
 rng=np.random.default_rng(71100+seed);yy,xx=np.mgrid[0:8,0:8]
 pd=lambda x,c:np.minimum(abs(x-c),8-abs(x-c))
 amp=.35+1.15*np.exp(-(pd(xx,1.5)**2+pd(yy,2)**2)/2)+.8*np.exp(-(pd(xx,5.5)**2+pd(yy,5)**2)/(2*1.2**2))
 return (amp*np.exp(1j*.12*rng.normal(size=(8,8)))).ravel()+.005*(rng.normal(size=64)+1j*rng.normal(size=64))
def metrics(value,reference):
 p=np.abs(value)**2 if np.iscomplexobj(value) else np.asarray(value)
 q=np.abs(reference)**2
 return {"state_density_correlation":float(np.corrcoef(p,q)[0,1]),
 "histogram_similarity":histogram_similarity(p,q),
 "spatial_autocorrelation_similarity":spatial_similarity(p,q),
 "rank_correlation":float(np.corrcoef(ranks(p),ranks(q))[0,1]),
 "top_peak_jaccard":overlap(p,q,True),"bottom_trough_jaccard":overlap(p,q,False)}
def run():
 base=base_edges();a0=adjacency(base);rows=[]
 for seed in range(6):
  formed=evolve(initial(seed),a0,FORM);reference=evolve(formed,a0,DAMAGE+RECOVER)
  for k in LEVELS:
   e,accepted=rewire(base,np.random.default_rng(91100+seed*100+k),k)
   damaged=evolve(formed,adjacency(e),DAMAGE);recovered=evolve(damaged,a0,RECOVER)
   p=np.abs(recovered)**2
   variants=[("topology_restored",recovered),
    ("spatial_shuffle_control",np.random.default_rng(101100+seed*100+k).permutation(p))]
   prng=np.random.default_rng(111100+seed*100+k)
   phase=np.abs(recovered)*np.exp(1j*prng.uniform(-np.pi,np.pi,64))
   variants.append(("phase_randomized_control",evolve(phase,a0,RECOVER)))
   for condition,value in variants:
    row={"seed":seed,"swaps":k,"condition":condition,"accepted_swaps":accepted}
    row.update(metrics(value,reference));rows.append(row)
 return {"experiment":"OMEGA-LIGHT-STATE-AND-ORGANIZATION-CONTROLS-012",
 "model":{"type":"2D periodic DNLS toy model","grid":"8x8","nodes":64,"edges":128,"degree":4,
 "gamma":GAMMA,"coupling":1.0,"dt":DT,"formation_steps":FORM,"rewire_steps":DAMAGE,
 "restored_topology_steps":RECOVER,"seeds":6,"initial_condition":"two separated Gaussian amplitude peaks with weak random phase/noise"},
 "levels":list(LEVELS),"controls":["topology restored after rewiring","spatial shuffle preserving exact intensity histogram","randomized phases preserving amplitude followed by intact-topology evolution"],
 "results":rows}
if __name__=="__main__":print(json.dumps(run(),indent=2))
