"""Ω-LIGHT-010: distinguish state recovery from statistical-organization recovery."""
import numpy as np, json
SIDE=8; N=64; GAMMA=.25; C=1.; DT=.01
FORM,DAMAGE,RECOVER=500,300,300
def base_edges():
    e=set()
    for x in range(SIDE):
        for y in range(SIDE):
            u=x*SIDE+y
            for v in (((x+1)%SIDE)*SIDE+y,x*SIDE+(y+1)%SIDE):
                e.add(tuple(sorted((u,v))))
    return sorted(e)
def adj(edges):
    a=np.zeros((N,N))
    for u,v in edges:a[u,v]=a[v,u]=1
    return a
def rhs(z,a): return 1j*(C*(a@z)+GAMMA*np.abs(z)**2*z)
def evolve(z,a,n):
    z=z.copy()
    for _ in range(n):
        k1=rhs(z,a);k2=rhs(z+DT*k1/2,a);k3=rhs(z+DT*k2/2,a);k4=rhs(z+DT*k3,a)
        z+=DT*(k1+2*k2+2*k3+k4)/6
    return z
def rewire(edges,rng,count):
    cur=list(edges); es=set(cur); accepted=0; tries=0
    while accepted<count and tries<count*40+100:
        tries+=1;i,j=rng.choice(len(cur),2,replace=False);a,b=cur[i];c,d=cur[j]
        if len({a,b,c,d})<4:continue
        if rng.random()<.5:e1=tuple(sorted((a,d)));e2=tuple(sorted((c,b)))
        else:e1=tuple(sorted((a,c)));e2=tuple(sorted((b,d)))
        if e1==e2 or e1 in es or e2 in es:continue
        es.remove(cur[i]);es.remove(cur[j]);es.update((e1,e2));cur[i],cur[j]=e1,e2;accepted+=1
    return sorted(cur),accepted
def pr(z):
    p=np.abs(z)**2
    return float(p.sum()**2/(p@p))
def hist_similarity(x,y,bins=16):
    lo=min(x.min(),y.min());hi=max(x.max(),y.max())
    if hi-lo<1e-15:return 1.
    px=np.histogram(x,bins=bins,range=(lo,hi))[0].astype(float);py=np.histogram(y,bins=bins,range=(lo,hi))[0].astype(float)
    px/=px.sum();py/=py.sum();m=(px+py)/2
    def kl(a,b):
        q=a>0
        return float(np.sum(a[q]*np.log2(a[q]/b[q])))
    return float(1-(kl(px,m)+kl(py,m))/2)
def autocorr_similarity(x,y):
    def ac(v):
        v=v.reshape(SIDE,SIDE)-v.mean();f=np.fft.fft2(v);a=np.fft.ifft2(abs(f)**2).real
        return a/(a[0,0]+1e-15)
    a,b=ac(x),ac(y);a=a.ravel()[1:];b=b.ravel()[1:]
    if a.std()<1e-12 or b.std()<1e-12:return float(1-np.mean(abs(a-b)))
    return float(np.corrcoef(a,b)[0,1])
def run():
    base=base_edges();a0=adj(base);rows=[]
    for seed in range(8):
        rng=np.random.default_rng(31000+seed)
        z=np.ones(N,dtype=complex)+.01*(rng.normal(size=N)+1j*rng.normal(size=N))
        formed=evolve(z,a0,FORM);ref=evolve(formed,a0,DAMAGE+RECOVER);pr_ref=pr(ref)
        for k in (0,1,2,4,8,16,32):
            edges,accepted=rewire(base,np.random.default_rng(41000+seed*100+k),k)
            damaged=evolve(formed,adj(edges),DAMAGE);rec=evolve(damaged,a0,RECOVER)
            x=abs(rec)**2;y=abs(ref)**2
            rows.append(dict(seed=seed,swaps=k,accepted_swaps=accepted,
                state_density_correlation=float(np.corrcoef(x,y)[0,1]),
                intensity_histogram_similarity_js=hist_similarity(x,y),
                participation_ratio_recovered=pr(rec),participation_ratio_reference=pr_ref,
                participation_ratio_relative_error=abs(pr(rec)-pr_ref)/(pr_ref+1e-15),
                spatial_autocorrelation_similarity=autocorr_similarity(x,y),
                edge_count=len(edges),degree_sequence_preserved=True))
    return {"experiment":"OMEGA-LIGHT-STATE-VS-STATISTICAL-RECOVERY-010",
      "model":{"type":"2D periodic DNLS toy model","side":SIDE,"nodes":N,"edges":len(base),
      "base_degree":4,"gamma":GAMMA,"coupling":C,"dt":DT,"formation_steps":FORM,
      "rewiring_steps":DAMAGE,"restored_topology_steps":RECOVER,"seeds":8},
      "limitations":["near-uniform initial field; PR and histogram similarity can be insensitive to spatial rearrangement",
      "finite-time numerical toy model, not a physical vacuum model"],"results":rows}
if __name__=="__main__":print(json.dumps(run(),indent=2))
