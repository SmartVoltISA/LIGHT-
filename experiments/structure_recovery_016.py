"""OMEGA-LIGHT-STRUCTURE-RECOVERY-016: disruption and recovery in a DNLS network."""
import numpy as np, json
N=64; SIDE=8; DT=.01; GAMMA=.25; COUPLING=1.0
def base_edges():
 e=set()
 for y in range(SIDE):
  for x in range(SIDE):
   u=y*SIDE+x
   e.add(tuple(sorted((u,y*SIDE+(x+1)%SIDE))))
   e.add(tuple(sorted((u,((y+1)%SIDE)*SIDE+x))))
 return sorted(e)
BASE=base_edges()
def adjacency(edges):
 a=np.zeros((N,N))
 for u,v in edges:a[u,v]=a[v,u]=1.
 return a
def initial(seed):
 rng=np.random.default_rng(20261223+seed); yy,xx=np.mgrid[:SIDE,:SIDE]
 amp=.22+1.1*np.exp(-((xx-2)**2+(yy-2)**2)/2.3)+.8*np.exp(-((xx-5.4)**2+(yy-5)**2)/3.1)
 return amp.ravel()*np.exp(1j*rng.normal(0,.04,N))
def rhs(z,a):return -1j*(COUPLING*(a@z)+GAMMA*np.abs(z)**2*z)
def evolve(z,edges,steps):
 a=adjacency(edges)
 for _ in range(steps):
  k1=rhs(z,a);k2=rhs(z+DT*k1/2,a);k3=rhs(z+DT*k2/2,a);k4=rhs(z+DT*k3,a)
  z=z+DT*(k1+2*k2+2*k3+k4)/6
 return z
def random_swaps(edges,rng,n):
 cur=set(edges);accepted=attempts=0
 while accepted<n and attempts<n*500:
  attempts+=1;arr=list(cur);i,j=rng.choice(len(arr),2,replace=False);(a,b),(c,d)=arr[i],arr[j]
  if len({a,b,c,d})<4:continue
  pp=((tuple(sorted((a,c))),tuple(sorted((b,d)))) if rng.integers(2)==0 else (tuple(sorted((a,d))),tuple(sorted((b,c)))))
  if pp[0]==pp[1] or pp[0] in cur or pp[1] in cur:continue
  cur.remove(arr[i]);cur.remove(arr[j]);cur.update(pp);accepted+=1
 if accepted!=n:raise RuntimeError("swap budget not met")
 return sorted(cur)
def adaptive_intensity_rewire(edges,z,seed,n=12):
 rng=np.random.default_rng(101000+seed);cur=set(edges)
 for _ in range(n):
  arr=list(cur);best=bestscore=None
  for __ in range(100):
   i,j=rng.choice(len(arr),2,replace=False);(a,b),(c,d)=arr[i],arr[j]
   if len({a,b,c,d})<4:continue
   for pairs in [((a,c),(b,d)),((a,d),(b,c))]:
    pp=tuple(tuple(sorted(x)) for x in pairs)
    if pp[0]==pp[1] or pp[0] in cur or pp[1] in cur:continue
    score=abs(abs(z[pp[0][0]])**2-abs(z[pp[0][1]])**2)+abs(abs(z[pp[1][0]])**2-abs(z[pp[1][1]])**2)
    if bestscore is None or score<bestscore:bestscore=score;best=(arr[i],arr[j],pp)
  if best is None:raise RuntimeError("adaptive swap not found")
  e1,e2,pp=best;cur.remove(e1);cur.remove(e2);cur.update(pp)
 return sorted(cur)
def phase_perturb(z,seed):
 rng=np.random.default_rng(81000+seed);z=z.copy();idx=rng.choice(N,size=16,replace=False)
 z[idx]*=np.exp(1j*rng.uniform(-np.pi,np.pi,len(idx)));return z
def spatial_ac(x):
 v=np.asarray(x).reshape(SIDE,SIDE);v=v-v.mean();f=np.fft.fft2(v);ac=np.fft.ifft2(np.abs(f)**2).real
 return ac/(ac[0,0]+1e-15)
def metrics(z,ref):
 p=np.abs(z)**2;q=np.abs(ref)**2;a=spatial_ac(p).ravel()[1:];b=spatial_ac(q).ravel()[1:]
 return {"intensity_corr":float(np.corrcoef(p,q)[0,1]),"spatial_autocorr_corr":float(np.corrcoef(a,b)[0,1]),
 "participation_ratio":float(p.sum()**2/(p@p)),"pr_relative_error":float(abs((p.sum()**2/(p@p))-(q.sum()**2/(q@q)))/(q.sum()**2/(q@q)))}
def run():
 modes=("sham","phase_perturb_fixed","topology_damage_persistent","topology_damage_restore","topology_damage_adaptive");rows=[]
 for seed in range(12):
  formed=evolve(initial(seed),BASE,300);ref=evolve(formed,BASE,850);zstart=evolve(formed,BASE,250)
  for mode in modes:
   z=zstart.copy();edges=BASE.copy()
   if mode=="phase_perturb_fixed":z=phase_perturb(z,seed)
   elif mode.startswith("topology_damage"):edges=random_swaps(edges,np.random.default_rng(91000+seed),12)
   z=evolve(z,edges,200)
   if mode=="topology_damage_restore":edges=BASE.copy()
   elif mode=="topology_damage_adaptive":edges=adaptive_intensity_rewire(edges,z,seed,12)
   z=evolve(z,edges,400);m=metrics(z,ref);degree=np.bincount(np.asarray(edges).ravel(),minlength=N)
   m.update({"seed":seed,"mode":mode,"edge_count":len(edges),"degree_preserved":bool(np.all(degree==4)),
   "norm_relative_drift_vs_ref":float(abs(np.vdot(z,z).real-np.vdot(ref,ref).real)/np.vdot(ref,ref).real)});rows.append(m)
 summary={}
 for mode in modes:
  rr=[r for r in rows if r["mode"]==mode]
  summary[mode]={k:float(np.mean([r[k] for r in rr])) for k in ("intensity_corr","spatial_autocorr_corr","participation_ratio","pr_relative_error","norm_relative_drift_vs_ref")}
  summary[mode]["sd_intensity_corr"]=float(np.std([r["intensity_corr"] for r in rr],ddof=1))
 out={"experiment":"OMEGA-LIGHT-STRUCTURE-RECOVERY-016","parameters":{"seeds":12,"nodes":64,"edges":128,"degree":4,"gamma":GAMMA,"coupling":COUPLING,"dt":DT,"formation_steps":300,"pre_intervention_steps":250,"intervention_steps":200,"recovery_steps":400,"topology_damage_swaps":12,"phase_perturbation_nodes":16},"metric":"Final intensity Pearson correlation against same-seed sham at identical elapsed time","summary":summary,"rows":rows,"integrity":{"runs":len(rows),"max_norm_drift":max(r["norm_relative_drift_vs_ref"] for r in rows),"all_degree_preserved":all(r["degree_preserved"] for r in rows),"all_edge_counts_128":all(r["edge_count"]==128 for r in rows)}}
 print(json.dumps(out,indent=2))
if __name__=="__main__":run()
