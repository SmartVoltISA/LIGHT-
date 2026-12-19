"""OMEGA-LIGHT-STRUCTURE-006: adaptive relational network pilot."""
import json
import numpy as np
N=8; DT=.02; T_DRIVE=30.; T_FREE=50.; CHIRPS=[0.,1.,3.,6.]; SEEDS=[0,1,2,3,4]
OMEGA_BASE=np.linspace(-.4,.4,N); K=2.; ETA=1.2; DECAY=.35
COHERENCE_THRESHOLD=.45; ROW_BUDGET=1.5; DRIVE_AMPLITUDE=1.

def normalize_weights(w):
    w=(w+w.T)/2; np.fill_diagonal(w,0.); np.clip(w,0.,1.,out=w)
    for _ in range(50):
        scale=np.minimum(1.,ROW_BUDGET/np.maximum(w.sum(axis=1),1e-12))
        w *= np.sqrt(scale[:,None]*scale[None,:])
    return w

def rhs(y,t,chirp,adaptive,drive_enabled,omega):
    th=y[:N]; w=y[N:].reshape(N,N)
    if drive_enabled and t<T_DRIVE:
        x=(t-T_DRIVE/2)/(T_DRIVE/5); amp=DRIVE_AMPLITUDE*np.exp(-.5*x*x)
        phi=chirp*2*np.pi*((t-T_DRIVE/2)/T_DRIVE)**2
    else: amp=0.; phi=0.
    dth=omega+K/N*np.sum(w*np.sin(th[None,:]-th[:,None]),axis=1)+amp*np.sin(phi-th)
    if adaptive:
        dw=ETA*np.maximum(np.cos(th[:,None]-th[None,:])-COHERENCE_THRESHOLD,0.)-DECAY*w
        np.fill_diagonal(dw,0.)
    else: dw=np.zeros_like(w)
    return np.r_[dth,dw.ravel()]

def graph_metrics(w,threshold=.25):
    adj=w>threshold; np.fill_diagonal(adj,False); seen=set(); comps=[]
    for start in range(N):
        if start in seen: continue
        stack=[start]; seen.add(start); comp=[]
        while stack:
            u=stack.pop(); comp.append(u)
            for v in np.where(adj[u])[0]:
                if int(v) not in seen: seen.add(int(v)); stack.append(int(v))
        comps.append(sorted(comp))
    return {"edge_count":int(np.count_nonzero(np.triu(adj,1))),"components":comps,
      "component_sizes":sorted([len(c) for c in comps],reverse=True),
      "largest_component_fraction":max(map(len,comps))/N}

def metrics(th,w):
    upper=w[np.triu_indices(N,1)]
    return {"order_parameter":float(abs(np.mean(np.exp(1j*th)))),
      "mean_edge_weight":float(np.mean(upper)),"weight_std":float(np.std(upper)),
      "weight_l1":float(np.sum(upper)),**graph_metrics(w)}

def run_one(seed,chirp,adaptive=True,drive_enabled=True):
    rng=np.random.default_rng(seed); omega=OMEGA_BASE+rng.normal(0.,.02,N)
    th=rng.uniform(-np.pi,np.pi,N); y=np.r_[th,np.zeros(N*N)]
    steps=int((T_DRIVE+T_FREE)/DT); snaps=[]
    for k in range(steps+1):
        t=k*DT
        if k in (0,int(T_DRIVE/DT),int((T_DRIVE+T_FREE/2)/DT),steps):
            snaps.append({"time":float(t),**metrics(y[:N].copy(),y[N:].reshape(N,N).copy())})
        if k==steps: break
        f=lambda z,tt: rhs(z,tt,chirp,adaptive,drive_enabled,omega)
        a=f(y,t); b=f(y+DT*a/2,t+DT/2); c=f(y+DT*b/2,t+DT/2); d=f(y+DT*c,t+DT)
        y += DT*(a+2*b+2*c+d)/6
        y[N:]=normalize_weights(y[N:].reshape(N,N)).ravel()
    w=y[N:].reshape(N,N).copy()
    return {"seed":seed,"chirp":chirp,"snapshots":snaps,"final_weights":w.tolist(),
      "max_weight":float(w.max()),"row_sum_max":float(w.sum(axis=1).max())}

def run():
    sweep=[]
    for chirp in CHIRPS:
        rows=[run_one(seed,chirp) for seed in SEEDS]
        sweep.append({"chirp":chirp,
          "seed_summaries":[{"seed":r["seed"],"at_drive_end":r["snapshots"][1],"at_final":r["snapshots"][-1]} for r in rows],
          "mean_final_order":float(np.mean([r["snapshots"][-1]["order_parameter"] for r in rows])),
          "mean_final_edges":float(np.mean([r["snapshots"][-1]["edge_count"] for r in rows])),
          "mean_final_largest_component_fraction":float(np.mean([r["snapshots"][-1]["largest_component_fraction"] for r in rows]))})
    return {"experiment":"OMEGA-LIGHT-STRUCTURE-006","status":"exploratory pilot; not preregistered",
      "model":"8 classical phase oscillators with adaptive symmetric weighted graph",
      "parameters":{"N":N,"dt":DT,"drive_duration":T_DRIVE,"free_duration":T_FREE,
        "chirps":CHIRPS,"seeds":SEEDS,"frequency_base":OMEGA_BASE.tolist(),"frequency_jitter_sd":.02,
        "phase_coupling_K":K,"learning_rate":ETA,"weight_decay":DECAY,
        "coherence_threshold":COHERENCE_THRESHOLD,"per_node_weight_budget":ROW_BUDGET,
        "drive_amplitude":DRIVE_AMPLITUDE,"graph_threshold":.25},
      "sweep":sweep,
      "controls":{"adaptive_drive":run_one(0,3.,True,True)["snapshots"],
        "fixed_zero_graph_drive":run_one(0,3.,False,True)["snapshots"],
        "adaptive_no_drive":run_one(0,3.,True,False)["snapshots"]}}
if __name__=="__main__": print(json.dumps(run(),indent=2))
