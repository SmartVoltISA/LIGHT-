"""OMEGA-LIGHT-STRUCTURE-008: growth versus structural reorganization."""
import json
import numpy as np

N=8; DT=0.02; T=60.0; STEPS=int(T/DT)
SEEDS=[0,1,2,3,4]; CHIRPS=[0.0,1.0,3.0,6.0]
OMEGA_BASE=np.linspace(-0.4,0.4,N)
K=2.0; ETA=1.2; DECAY=0.35; CTH=0.45; BUDGET=1.5
GROUP_RATE=0.8; GROUP_DECAY=0.18; GROUP_BOOST=1.0; EDGE_THRESHOLD=0.25

def normalize_weights(w):
    w=(w+w.T)/2; np.fill_diagonal(w,0.0); np.clip(w,0.0,1.0,out=w)
    scale=np.minimum(1.0,BUDGET/np.maximum(w.sum(axis=1),1e-12))
    w*=np.minimum(scale[:,None],scale[None,:])
    return w

def components(w):
    adj=w>EDGE_THRESHOLD; np.fill_diagonal(adj,False)
    seen=set(); out=[]
    for s in range(N):
        if s in seen: continue
        stack=[s]; seen.add(s); c=[]
        while stack:
            u=stack.pop(); c.append(u)
            for v in np.where(adj[u])[0]:
                v=int(v)
                if v not in seen: seen.add(v); stack.append(v)
        out.append(c)
    return out

def metrics(theta,w,q,previous_adj=None):
    adj=w>EDGE_THRESHOLD; np.fill_diagonal(adj,False)
    deg=adj.sum(axis=1).astype(float)
    comp=components(w)
    upper=np.triu_indices(N,1)
    edge_count=int(adj[upper].sum())
    centralization=float(np.sum(deg.max()-deg)/((N-1)*(N-2)))
    p=deg/deg.sum() if deg.sum()>0 else np.zeros(N)
    nz=p[p>0]
    degree_entropy=float(-np.sum(nz*np.log(nz))/np.log(N)) if len(nz) else 0.0
    if previous_adj is None: turnover=0.0
    else:
        a=previous_adj[upper]; b=adj[upper]
        union=int(np.logical_or(a,b).sum())
        turnover=float(np.logical_xor(a,b).sum()/union) if union else 0.0
    hubs=np.where(deg==deg.max())[0].tolist() if deg.max()>0 else []
    return {"edge_count":edge_count,"component_sizes":sorted([len(c) for c in comp],reverse=True),
      "largest_component_fraction":max(map(len,comp))/N,"degree_vector":deg.astype(int).tolist(),
      "hub_nodes":hubs,"max_degree":int(deg.max()),"degree_centralization":centralization,
      "degree_entropy_normalized":degree_entropy,"edge_turnover_since_previous":turnover,
      "group_memory_mean":float(np.mean(q[np.triu_indices(N,1)])),
      "phase_order":float(abs(np.mean(np.exp(1j*theta))))}

def derivative(y,t,omega,chirp,drive_enabled=True):
    theta=y[:N]; w=y[N:N+N*N].reshape(N,N); q=y[N+N*N:].reshape(N,N)
    if drive_enabled and t<30:
        x=(t-15)/6; amp=np.exp(-.5*x*x)
        light_phase=chirp*2*np.pi*((t-15)/30)**2
    else: amp=0.; light_phase=0.
    dtheta=omega+K/N*np.sum(w*np.sin(theta[None,:]-theta[:,None]),axis=1)
    dtheta+=amp*np.sin(light_phase-theta)
    coherence=np.maximum(np.cos(theta[:,None]-theta[None,:])-CTH,0.0)
    np.fill_diagonal(coherence,0.)
    comps=components(w); labels=np.zeros(N,dtype=int)
    for ix,c in enumerate(comps): labels[c]=ix
    same=(labels[:,None]==labels[None,:]).astype(float); np.fill_diagonal(same,0.)
    dq=GROUP_RATE*same*(1-q)-GROUP_DECAY*q; np.fill_diagonal(dq,0.)
    dw=ETA*coherence*(1+GROUP_BOOST*q)-DECAY*w
    return np.concatenate([dtheta,dw.ravel(),dq.ravel()])

def run_one(seed,chirp,drive_enabled=True):
    rng=np.random.default_rng(seed); omega=OMEGA_BASE+rng.normal(0,.02,N)
    theta=rng.uniform(-np.pi,np.pi,N); y=np.concatenate([theta,np.zeros(2*N*N)])
    sample={0,int(15/DT),int(30/DT),int(45/DT),STEPS}
    snaps=[]; prev=None
    for step in range(STEPS+1):
        t=step*DT
        if step in sample:
            w=y[N:N+N*N].reshape(N,N).copy(); q=y[N+N*N:].reshape(N,N).copy()
            mm=metrics(y[:N].copy(),w,q,prev)
            snaps.append({"time":float(t),**mm}); prev=w>EDGE_THRESHOLD
        if step==STEPS: break
        f=lambda z,tt: derivative(z,tt,omega,chirp,drive_enabled)
        k1=f(y,t); k2=f(y+DT*k1/2,t+DT/2); k3=f(y+DT*k2/2,t+DT/2); k4=f(y+DT*k3,t+DT)
        y+=DT*(k1+2*k2+2*k3+k4)/6
        w=normalize_weights(y[N:N+N*N].reshape(N,N)); q=y[N+N*N:].reshape(N,N)
        np.clip(q,0,1,out=q); np.fill_diagonal(q,0)
        y[N:N+N*N]=w.ravel(); y[N+N*N:]=q.ravel()
    return {"seed":seed,"chirp":chirp,"drive_enabled":drive_enabled,"snapshots":snaps,
      "final_weights":y[N:N+N*N].reshape(N,N).tolist(),
      "max_row_sum":float(y[N:N+N*N].reshape(N,N).sum(axis=1).max())}

def run_experiment():
    conditions=[]
    for name,drive,chirp in [("no_light",False,0.0)]+[(f"light_chirp_{c:g}",True,c) for c in CHIRPS]:
        runs=[run_one(s,chirp,drive) for s in SEEDS]
        finals=[r["snapshots"][-1] for r in runs]
        conditions.append({"condition":name,"runs":runs,
          "mean_final_edges":float(np.mean([x["edge_count"] for x in finals])),
          "mean_final_centralization":float(np.mean([x["degree_centralization"] for x in finals])),
          "mean_final_largest_component":float(np.mean([x["largest_component_fraction"] for x in finals])),
          "mean_final_degree_entropy":float(np.mean([x["degree_entropy_normalized"] for x in finals])),
          "mean_final_turnover":float(np.mean([x["edge_turnover_since_previous"] for x in finals]))})
    no_runs=conditions[0]["runs"]
    light_runs=next(x["runs"] for x in conditions if x["condition"]=="light_chirp_3")
    paired=[]
    for seed,nr,lr in zip(SEEDS,no_runs,light_runs):
        a=nr["snapshots"][-1]; b=lr["snapshots"][-1]
        paired.append({"seed":seed,"no_light":a,"light_chirp_3":b,
          "delta_edges":b["edge_count"]-a["edge_count"],
          "delta_centralization":b["degree_centralization"]-a["degree_centralization"],
          "delta_largest_component":b["largest_component_fraction"]-a["largest_component_fraction"]})
    return {"experiment":"OMEGA-LIGHT-STRUCTURE-008",
      "status":"exploratory controlled comparison; not preregistered",
      "question":"Does equal-envelope phase/chirp light forcing change network organization beyond spontaneous link accumulation?",
      "model":"8 classical phase oscillators with adaptive symmetric links and emergent-component memory feedback; prescribed classical external drive",
      "parameters":{"N":N,"dt":DT,"duration":T,"drive_until":30.0,"seeds":SEEDS,
        "chirps":CHIRPS,"phase_coupling":K,"link_learning_rate":ETA,"link_decay":DECAY,
        "coherence_threshold":CTH,"group_memory_rate":GROUP_RATE,"group_memory_decay":GROUP_DECAY,
        "group_feedback_gain":GROUP_BOOST,"per_node_weight_budget":BUDGET,
        "edge_threshold":EDGE_THRESHOLD,"drive_envelope":"Gaussian centered at t=15, sigma=6",
        "chirp_phase":"chirp*2*pi*((t-15)/30)^2"},
      "conditions":conditions,"paired_no_light_vs_chirp3":paired,
      "interpretation_limits":["This is a classical phenomenological network, not a physical light-matter simulation.",
        "The light-like drive is a prescribed phase forcing; it does not model photons or energy exchange.",
        "The same Gaussian envelope is used, but chirp changes the temporal phase and resulting forcing trajectory.",
        "The link-learning and group-memory rules are stipulated model assumptions.",
        "Connected components depend on a fixed weight threshold; hub and centralization metrics are finite-network descriptors.",
        "Five seeds and eight nodes are exploratory, not sufficient for universal claims.",
        "No-light self-organization is possible in this model; any light effect is conditional on these rules and parameters."]}

if __name__=="__main__": print(json.dumps(run_experiment(),indent=2))
