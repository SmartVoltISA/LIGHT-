#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-013: matched 2-D Allen–Cahn vs Cahn–Hilliard comparison.
Requires NumPy. Periodic square grid; Fourier semi-implicit time stepping.
Dimensionless scalar phase-field comparison, not calibrated material physics.
"""
import json
import numpy as np

N, BOX, DT, STEPS = 64, 64.0, 0.002, 5000
DX = BOX / N
SEEDS = range(5)
SAMPLE_STEPS = [0, 100, 250, 500, 1000, 2000, 3500, 5000]
D, R, MOBILITY, KAPPA, A = 1.0, 1.0, 1.0, 1.0, 1.0
k = 2*np.pi*np.fft.fftfreq(N, d=DX)
kx, ky = np.meshgrid(k, k, indexing="ij")
k2 = kx*kx + ky*ky

def interface_edges(u):
    p = u >= 0.0
    return int(np.count_nonzero(p != np.roll(p, 1, 0)) +
               np.count_nonzero(p != np.roll(p, 1, 1)))

def energy(u, model):
    ux = (np.roll(u,-1,0)-np.roll(u,1,0))/(2*DX)
    uy = (np.roll(u,-1,1)-np.roll(u,1,1))/(2*DX)
    if model == "allen_cahn":
        f = .5*D*(ux*ux+uy*uy)-.5*R*u*u+.25*u**4
    else:
        f = .5*KAPPA*(ux*ux+uy*uy)-.5*A*u*u+.25*u**4
    return float(np.mean(f))

def evolve(model, seed):
    rng = np.random.default_rng(20261231+seed)
    u = .08*rng.normal(size=(N,N))
    u -= u.mean()
    initial_mean = float(u.mean())
    samples = []
    for step in range(STEPS+1):
        if step in SAMPLE_STEPS:
            samples.append({"step":step,"time":step*DT,
                "interface_edges":interface_edges(u),
                "energy_density":energy(u,model),"mean":float(u.mean()),
                "rms":float(np.sqrt(np.mean(u*u))),
                "min":float(u.min()),"max":float(u.max())})
        if step == STEPS: break
        uh = np.fft.fft2(u)
        if model == "allen_cahn":
            linear = -D*k2+R
            u = np.fft.ifft2((uh-DT*np.fft.fft2(u**3))/(1-DT*linear)).real
        else:
            linear = -MOBILITY*KAPPA*k2**2+MOBILITY*A*k2
            u = np.fft.ifft2((uh-DT*MOBILITY*k2*np.fft.fft2(u**3))/(1-DT*linear)).real
    return {"seed":seed,"initial_mean":initial_mean,"samples":samples}

def main():
    runs = {m:[evolve(m,s) for s in SEEDS] for m in ("allen_cahn","cahn_hilliard")}
    summary = {}
    for model, group in runs.items():
        summary[model] = []
        for j, step in enumerate(SAMPLE_STEPS):
            rr = [run["samples"][j] for run in group]
            summary[model].append({"time":step*DT,
                "median_interface_edges":float(np.median([x["interface_edges"] for x in rr])),
                "min_interface_edges":int(min(x["interface_edges"] for x in rr)),
                "max_interface_edges":int(max(x["interface_edges"] for x in rr)),
                "median_energy_density":float(np.median([x["energy_density"] for x in rr])),
                "median_mean":float(np.median([x["mean"] for x in rr])),
                "median_rms":float(np.median([x["rms"] for x in rr]))})
    ch_drift = max(abs(x["mean"]-run["initial_mean"])
        for run in runs["cahn_hilliard"] for x in run["samples"])
    energy_increases = {m:sum(run["samples"][i+1]["energy_density"] >
        run["samples"][i]["energy_density"]+1e-8
        for run in group for i in range(len(SAMPLE_STEPS)-1))
        for m,group in runs.items()}
    print(json.dumps({"experiment":"Ω-BOUNDARY-PHASE-013","date":"2026-12-31",
      "model_class":"dimensionless 2-D scalar phase-field PDE comparison",
      "grid":{"N":N,"box_length":BOX,"dx":DX,"periodic":True},
      "integration":{"dt":DT,"steps":STEPS,"final_time":DT*STEPS,
        "method":"Fourier semi-implicit; nonlinear term explicit"},
      "initial_conditions":{"seeds":list(SEEDS),"noise_sd":.08,
        "mean_subtracted":True,"same_seed_initial_fields":True},
      "parameters":{"Allen-Cahn":{"D":D,"R":R},
        "Cahn-Hilliard":{"mobility":MOBILITY,"kappa":KAPPA,"A":A}},
      "equations":{"Allen-Cahn":"du/dt = D*lap(u) + R*u - u^3",
        "Cahn-Hilliard":"du/dt = M*lap(-kappa*lap(u) - A*u + u^3)"},
      "summary":summary,"runs":runs,
      "checks":{"cahn_hilliard_max_abs_mean_drift":float(ch_drift),
        "sampled_energy_increase_events_gt_1e-8":energy_increases},
      "interface_metric":"periodic nearest-neighbour sign-changing grid edges",
      "limitations":["Dimensionless illustrative coefficients; no material calibration.",
        "The equations have different kinetics and characteristic time scales.",
        "Allen-Cahn does not conserve mean; Cahn-Hilliard conserves it to numerical precision.",
        "Interface edge count depends on grid and zero threshold.",
        "Five seeds are exploratory, not broad statistical characterization."]},
      ensure_ascii=False,indent=2))

if __name__ == "__main__": main()
