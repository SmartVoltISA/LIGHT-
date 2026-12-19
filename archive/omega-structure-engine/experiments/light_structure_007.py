"""OMEGA-LIGHT-STRUCTURE-007: emergent group-to-group feedback pilot."""
import json
import numpy as np

N=8; DT=0.02; T=80.0; STEPS=int(T/DT)
SEEDS=[0,1,2,3,4]; CHIRPS=[0.0,1.0,3.0,6.0]
OMEGA_BASE=np.linspace(-0.4,0.4,N)
K=2.0; ETA=1.2; DECAY=0.35; CTH=0.45; BUDGET=1.5
GROUP_RATE=0.8; GROUP_DECAY=0.18; GROUP_BOOST=1.0; EDGE_THRESHOLD=0.25

def normalize_weights(w):
    w=(w+w.T)/2; np.fill_diagonal(w,0.0); np.clip(w,0.0,1.0,out=w)
    for _ in range(30):
        scale=np.minimum(1.0,BUDGET/np.maximum(w.sum(axis=1),1e-12))
        w*=np.sqrt(scale[:,None]*scale[None,:])
    return w

def components_from_weights(w):
    adj=w>EDGE_THRESHOLD; np.fill_diagonal(adj,False)
    seen=set(); components=[]
    for start in range(N):
        if start in seen: continue
        stack=[start]; seen.add(start); component=[]
        while stack:
            u=stack.pop(); component.append(u)
            for v in np.where(adj[u])[0]:
                if int(v) not in seen: seen.add(int(v)); stack.append(int(v))
        components.append(component)
    return components

def component_labels(components):
    labels=np.zeros(N,dtype=int)
    for label,component in enumerate(components):
        for node in component: labels[node]=label
    return labels

def derivative(y,t,adaptive=True,hierarchical=True,drive_enabled=True,omega=None,chirp=3.0):
    theta=y[:N]; w=y[N:N+N*N].reshape(N,N); group_memory=y[N+N*N:].reshape(N,N)
    if drive_enabled and t<30.0:
        x=(t-15.0)/6.0; amplitude=np.exp(-0.5*x*x)
        light_phase=chirp*2*np.pi*((t-15.0)/30.0)**2
    else: amplitude=0.0; light_phase=0.0
    dtheta=omega+K/N*np.sum(w*np.sin(theta[None,:]-theta[:,None]),axis=1)
    dtheta+=amplitude*np.sin(light_phase-theta)
    if adaptive:
        coherence=np.maximum(np.cos(theta[:,None]-theta[None,:])-CTH,0.0)
        np.fill_diagonal(coherence,0.0)
        if hierarchical:
            labels=component_labels(components_from_weights(w))
            same_group=(labels[:,None]==labels[None,:]).astype(float)
            np.fill_diagonal(same_group,0.0)
            dgroup=GROUP_RATE*same_group*(1.0-group_memory)-GROUP_DECAY*group_memory
            np.fill_diagonal(dgroup,0.0)
            dw=ETA*coherence*(1.0+GROUP_BOOST*group_memory)-DECAY*w
        else:
            dgroup=np.zeros_like(group_memory); dw=ETA*coherence-DECAY*w
    else:
        dw=np.zeros_like(w); dgroup=np.zeros_like(group_memory)
    return np.concatenate([dtheta,dw.ravel(),dgroup.ravel()])

def graph_metrics(w):
    components=components_from_weights(w)
    return {"edge_count":int(np.count_nonzero(np.triu(w>EDGE_THRESHOLD,1))),
      "components":sorted([len(c) for c in components],reverse=True),
      "largest_component_fraction":max(map(len,components))/N}

def measure(theta,w,q):
    upper=w[np.triu_indices(N,1)]; qupper=q[np.triu_indices(N,1)]
    return {"order_parameter":float(abs(np.mean(np.exp(1j*theta)))),
      "weight_sum":float(np.sum(upper)),"group_memory_mean":float(np.mean(qupper)),
      **graph_metrics(w)}

def run_one(seed=0,chirp=3.0,adaptive=True,hierarchical=True,drive_enabled=True):
    rng=np.random.default_rng(seed); omega=OMEGA_BASE+rng.normal(0.0,0.02,N)
    theta=rng.uniform(-np.pi,np.pi,N); y=np.concatenate([theta,np.zeros(2*N*N)])
    snapshot_steps={0,int(30/DT),int(50/DT),STEPS}; snapshots=[]
    for step in range(STEPS+1):
        t=step*DT
        if step in snapshot_steps:
            w=y[N:N+N*N].reshape(N,N).copy(); q=y[N+N*N:].reshape(N,N).copy()
            snapshots.append({"time":float(t),**measure(y[:N].copy(),w,q)})
        if step==STEPS: break
        f=lambda z,tt: derivative(z,tt,adaptive,hierarchical,drive_enabled,omega,chirp)
        k1=f(y,t); k2=f(y+DT*k1/2,t+DT/2); k3=f(y+DT*k2/2,t+DT/2); k4=f(y+DT*k3,t+DT)
        y+=DT*(k1+2*k2+2*k3+k4)/6
        w=normalize_weights(y[N:N+N*N].reshape(N,N)); q=y[N+N*N:].reshape(N,N)
        np.clip(q,0.0,1.0,out=q); np.fill_diagonal(q,0.0)
        y[N:N+N*N]=w.ravel(); y[N+N*N:]=q.ravel()
    w=y[N:N+N*N].reshape(N,N).copy(); q=y[N+N*N:].reshape(N,N).copy()
    return {"seed":seed,"chirp":chirp,"snapshots":snapshots,
      "final_weights":w.tolist(),"final_group_memory":q.tolist(),
      "row_sum_max":float(w.sum(axis=1).max()),"max_weight":float(w.max())}

def run_experiment():
    sweep=[]
    for chirp in CHIRPS:
        runs=[run_one(seed,chirp) for seed in SEEDS]; finals=[r["snapshots"][-1] for r in runs]
        sweep.append({"chirp":chirp,"seed_final_metrics":finals,
          "mean_final_edges":float(np.mean([x["edge_count"] for x in finals])),
          "mean_largest_component_fraction":float(np.mean([x["largest_component_fraction"] for x in finals])),
          "mean_group_memory":float(np.mean([x["group_memory_mean"] for x in finals]))})
    adaptive=run_one(0,3.0,True,True,True); flat=run_one(0,3.0,True,False,True)
    fixed=run_one(0,3.0,False,False,True); no_drive=run_one(0,3.0,True,True,False)
    return {"experiment":"OMEGA-LIGHT-STRUCTURE-007","status":"exploratory pilot; not preregistered",
      "model":"8 classical phase oscillators; emergent connected components; second-order group-memory matrix feeds back into pairwise link learning",
      "parameters":{"N":N,"dt":DT,"duration":T,"drive_until":30.0,"free_evolution_until":80.0,
        "chirps":CHIRPS,"seeds":SEEDS,"phase_coupling":K,"link_learning_rate":ETA,"link_decay":DECAY,
        "coherence_threshold":CTH,"group_memory_rate":GROUP_RATE,"group_memory_decay":GROUP_DECAY,
        "group_feedback_gain":GROUP_BOOST,"weight_budget_per_node":BUDGET,"component_threshold":EDGE_THRESHOLD},
      "phase_sweep":sweep,
      "same_seed_controls":{"hierarchical_feedback":adaptive["snapshots"],"flat_pairwise_learning":flat["snapshots"],
        "fixed_no_learning":fixed["snapshots"],"hierarchical_no_light":no_drive["snapshots"]},
      "interpretation_limits":["Group layer is a phenomenological memory of nodes sharing an emergent component; no groups are preassigned.",
        "Learning rule is stipulated, not derived from fundamental physics.","Classical oscillator network, not a quantum or material model.",
        "Component count depends on reporting threshold.","Finite-time persistence is not proof of an asymptotically stable attractor."]}

if __name__=="__main__": print(json.dumps(run_experiment(),indent=2))
