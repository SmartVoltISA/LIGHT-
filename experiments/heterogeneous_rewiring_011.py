"""Ω-LIGHT-011: topology rewiring against a deliberately heterogeneous field."""
import numpy as np, json
SIDE=8; N=64; GAMMA=.25; C=1.; DT=.01
FORM,DAMAGE,RECOVER=500,300,300
LEVELS=(0,1,2,4,8,16,32)
def base_edges():
    e=set()
    for x in range(SIDE):
        for y in range(SIDE):
            u=x*SIDE+y
            for v in (((x+1)%SIDE)*SIDE+y, x*SIDE+(y+1)%SIDE):
                e.add(tuple(sorted((u,v))))
    return sorted(e)
def adjacency(edges):
    a=np.zeros((N,N))
    for u,v in edges:a[u,v]=a[v,u]=1.
    return a
def degree(edges):
    d=np.zeros(N,int)
    for u,v in edges:d[u]+=1;d[v]+=1
    return d
def rhs(z,a):return 1j*(C*(a@z)+GAMMA*np.abs(z)**2*z)
def evolve(z,a,steps):
    z=z.copy()
    for _ in range(steps):
        k1=rhs(z,a);k2=rhs(z+DT*k1/2,a);k3=rhs(z+DT*k2/2,a);k4=rhs(z+DT*k3,a)
        z+=DT*(k1+2*k2+2*k3+k4)/6
    return z
def rewire(edges,rng,swaps):
    cur=list(edges); es=set(cur); accepted=tries=0
    while accepted<swaps and tries<swaps*50+200:
        tries+=1;i,j=rng.choice(len(cur),2,replace=False);a,b=cur[i];c,d=cur[j]
        if len({a,b,c,d})<4:continue
        if rng.random()<.5:e1,e2=tuple(sorted((a,d))),tuple(sorted((c,b)))
        else:e1,e2=tuple(sorted((a,c))),tuple(sorted((b,d)))
        if e1==e2 or e1 in es or e2 in es:continue
        es.remove(cur[i]);es.remove(cur[j]);es.update((e1,e2));cur[i],cur[j]=e1,e2;accepted+=1
    return sorted(cur),accepted
def participation(z):
    p=np.abs(z)**2
    return float(p.sum()**2/(p@p))
def histogram_similarity(x,y,bins=20):
    lo=min(x.min(),y.min());hi=max(x.max(),y.max())
    px=np.histogram(x,bins=bins,range=(lo,hi))[0].astype(float)
    py=np.histogram(y,bins=bins,range=(lo,hi))[0].astype(float)
    px/=px.sum();py/=py.sum();m=(px+py)/2
    def kl(a,b):
        q=a>0
        return float(np.sum(a[q]*np.log2(a[q]/b[q])))
    return float(1-(kl(px,m)+kl(py,m))/2)
def spatial_similarity(x,y):
    def ac(v):
        v=v.reshape(SIDE,SIDE);v=v-v.mean()
        f=np.fft.fft2(v);a=np.fft.ifft2(np.abs(f)**2).real
        return a/(a[0,0]+1e-15)
    a,b=ac(x),ac(y);aa=a.ravel()[1:];bb=b.ravel()[1:]
    if aa.std()<1e-12 or bb.std()<1e-12:return float(1-np.mean(np.abs(aa-bb)))
    return float(np.corrcoef(aa,bb)[0,1])
def initial_field(seed):
    rng=np.random.default_rng(51100+seed)
    yy,xx=np.mgrid[0:SIDE,0:SIDE]
    def pdist(x,c):return np.minimum(np.abs(x-c),SIDE-np.abs(x-c))
    g1=np.exp(-(pdist(xx,1.5)**2+pdist(yy,2.)**2)/2)
    g2=np.exp(-(pdist(xx,5.5)**2+pdist(yy,5.)**2)/(2*1.2**2))
    amp=.35+1.15*g1+.8*g2
    phase=.12*rng.normal(size=(SIDE,SIDE))
    z=(amp*np.exp(1j*phase)).ravel()
    return z+.005*(rng.normal(size=N)+1j*rng.normal(size=N))
def run():
    base=base_edges();a0=adjacency(base);rows=[]
    for seed in range(8):
        formed=evolve(initial_field(seed),a0,FORM)
        reference=evolve(formed,a0,DAMAGE+RECOVER)
        for k in LEVELS:
            edges,accepted=rewire(base,np.random.default_rng(61100+seed*100+k),k)
            damaged=evolve(formed,adjacency(edges),DAMAGE)
            recovered=evolve(damaged,a0,RECOVER)
            p=np.abs(recovered)**2;pr=np.abs(reference)**2
            rows.append({
                "seed":seed,"swaps":k,"accepted_swaps":accepted,
                "state_density_correlation":float(np.corrcoef(p,pr)[0,1]),
                "histogram_similarity":histogram_similarity(p,pr),
                "spatial_autocorrelation_similarity":spatial_similarity(p,pr),
                "pr_recovered":participation(recovered),
                "pr_reference":participation(reference),
                "pr_relative_error":abs(participation(recovered)-participation(reference))/(participation(reference)+1e-15),
                "edge_count":len(edges),
                "degree_sequence_preserved":bool(np.array_equal(degree(edges),degree(base))),
                "norm_drift":abs(np.vdot(recovered,recovered).real-np.vdot(damaged,damaged).real)/np.vdot(damaged,damaged).real})
    return {"experiment":"OMEGA-LIGHT-HETEROGENEOUS-REWIRING-011",
      "model":{"type":"2D periodic DNLS toy model","side":SIDE,"nodes":N,"edges":128,
      "gamma":GAMMA,"coupling":C,"dt":DT,"formation_steps":FORM,
      "rewired_steps":DAMAGE,"restored_topology_steps":RECOVER,"seeds":8,
      "initial_state":"two separated smooth Gaussian amplitude peaks plus small complex noise"},
      "levels":list(LEVELS),"results":rows}
if __name__=="__main__":print(json.dumps(run(),indent=2))
