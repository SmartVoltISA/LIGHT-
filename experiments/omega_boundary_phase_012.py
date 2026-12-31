#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-012: 2D spontaneous domain formation and coarsening.
Model: explicit finite-difference Allen-Cahn on a periodic square grid.
Dependencies: numpy, scipy. Synthetic scalar order-parameter model only.
"""
import json
import numpy as np
from scipy.ndimage import label

N, DT, STEPS = 96, 0.1, 800
D, R, U, NOISE = 1.0, 1.0, 1.0, 0.08
SEEDS = range(10)
CHECKS = (0, 10, 25, 50, 100, 200, 400, 800)
STRUCTURE = np.array([[0,1,0],[1,1,1],[0,1,0]])

def energy_density(m):
    gx = (np.roll(m,-1,1)-np.roll(m,1,1))/2
    gy = (np.roll(m,-1,0)-np.roll(m,1,0))/2
    return float(np.mean(0.5*D*(gx*gx+gy*gy)-0.5*R*m*m+0.25*U*m**4))

def observe(m, step):
    plus = m >= 0
    # Periodic edge count: every sign-changing nearest-neighbour bond counted once.
    perimeter = int(np.count_nonzero(plus != np.roll(plus,1,axis=0)) +
                    np.count_nonzero(plus != np.roll(plus,1,axis=1)))
    # Raw component labels do not merge labels across opposite periodic seams;
    # use perimeter_edges as the seam-correct topology proxy.
    _, cp = label(plus, structure=STRUCTURE)
    _, cn = label(~plus, structure=STRUCTURE)
    return {"step":step,"time":round(step*DT,3),"interface_edges":perimeter,
            "positive_components_raw":int(cp),"negative_components_raw":int(cn),
            "mean_order_parameter":float(m.mean()),"free_energy_per_site":energy_density(m)}

def run(seed):
    rng=np.random.default_rng(seed)
    m=NOISE*rng.normal(size=(N,N))
    rows=[]
    for step in range(STEPS+1):
        if step in CHECKS:
            rows.append(observe(m,step))
        if step<STEPS:
            lap=(np.roll(m,1,0)+np.roll(m,-1,0)+np.roll(m,1,1)+np.roll(m,-1,1)-4*m)
            m += DT*(D*lap+R*m-U*m**3)
    return rows

runs={str(s):run(s) for s in SEEDS}
aggregate=[]
for i in range(len(CHECKS)):
    rows=[runs[str(s)][i] for s in SEEDS]
    p=[r["interface_edges"] for r in rows]
    aggregate.append({
        "time":rows[0]["time"],"median_interface_edges":int(np.median(p)),
        "min_interface_edges":min(p),"max_interface_edges":max(p),
        "median_positive_components_raw":float(np.median([r["positive_components_raw"] for r in rows])),
        "median_negative_components_raw":float(np.median([r["negative_components_raw"] for r in rows])),
        "median_free_energy_per_site":float(np.median([r["free_energy_per_site"] for r in rows]))
    })

# Stable homogeneous attractor control: r<0 makes m=0 linearly stable.
rng=np.random.default_rng(0)
mc=NOISE*rng.normal(size=(N,N))
for _ in range(STEPS):
    lap=np.roll(mc,1,0)+np.roll(mc,-1,0)+np.roll(mc,1,1)+np.roll(mc,-1,1)-4*mc
    mc += DT*(D*lap-1.0*mc-U*mc**3)

result={
 "experiment":"Ω-BOUNDARY-PHASE-012","date":"2026-12-31",
 "model":"2D scalar Allen-Cahn equation, periodic square domain",
 "equation":"dm/dt = D*laplacian(m) + R*m - U*m^3",
 "parameters":{"N":N,"dt":DT,"steps":STEPS,"physical_time":STEPS*DT,
               "D":D,"R":R,"U":U,"initial_noise_std":NOISE,
               "seeds":list(SEEDS),"boundary":"periodic"},
 "aggregate":aggregate,
 "per_seed_final":[{"seed":int(s),"interface_edges":runs[s][-1]["interface_edges"],
                    "positive_components_raw":runs[s][-1]["positive_components_raw"],
                    "negative_components_raw":runs[s][-1]["negative_components_raw"],
                    "mean_order_parameter":runs[s][-1]["mean_order_parameter"],
                    "free_energy_per_site":runs[s][-1]["free_energy_per_site"]} for s in runs],
 "stable_homogeneous_control":{"R":-1.0,"final_rms_order_parameter":float(np.sqrt(np.mean(mc*mc))),
                               "final_mean":float(mc.mean())},
 "limitations":[
  "Synthetic scalar order-parameter model, not a calibrated material simulation.",
  "2D interface length is approximated by sign-changing nearest-neighbour bonds on the periodic grid.",
  "Connected-component labels do not merge objects crossing opposite periodic seams; component counts are diagnostic only.",
  "No claim of universal boundary count or physical material identity.",
  "The finite run need not reach a true thermodynamic or numerical equilibrium."
 ]
}
print(json.dumps(result,ensure_ascii=False,indent=2))
