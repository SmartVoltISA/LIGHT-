#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-014: spatial/time refinement audit.
Requires NumPy. Dimensionless periodic 2-D scalar Allen–Cahn and Cahn–Hilliard.
"""
import json
import numpy as np

L, DT, T, SEEDS = 32.0, 0.002, 1.0, (0, 1)
GRIDS = (64, 128, 256)
TIMES = (0.0, 0.25, 0.5, 1.0)

def run(n, model, seed, dt=DT, final_time=T):
    dx=L/n
    k=2*np.pi*np.fft.fftfreq(n,d=dx)
    kx,ky=np.meshgrid(k,k,indexing="ij")
    k2=kx*kx+ky*ky
    rng=np.random.default_rng(9000+seed)
    white=rng.normal(size=(n,n))
    u=np.fft.ifft2(np.fft.fft2(white)*np.exp(-0.5*k2)).real
    u=0.08*u/u.std()
    u-=u.mean()
    sample_steps={round(t/dt):t for t in TIMES if t<=final_time}
    out=[]
    for step in range(round(final_time/dt)+1):
        if step in sample_steps:
            b=u>=0
            edges=int(np.count_nonzero(b!=np.roll(b,1,0))+
                      np.count_nonzero(b!=np.roll(b,1,1)))
            out.append({"time":sample_steps[step],"edges":edges,
                        "length_proxy":float(edges*dx),"mean":float(u.mean()),
                        "rms":float(np.sqrt(np.mean(u*u)))})
        if step==round(final_time/dt): break
        uh=np.fft.fft2(u)
        if model=="allen_cahn":
            u=np.fft.ifft2((uh-dt*np.fft.fft2(u**3))/(1-dt*(-k2+1))).real
        else:
            u=np.fft.ifft2((uh-dt*k2*np.fft.fft2(u**3))/(1-dt*(-k2*k2+k2))).real
    return out

def main():
    runs={}
    for n in GRIDS:
        runs[str(n)]={}
        for model in ("allen_cahn","cahn_hilliard"):
            runs[str(n)][model]=[{"seed":s,"samples":run(n,model,s)} for s in SEEDS]
    summary={}
    for n,models in runs.items():
        summary[n]={}
        for model,group in models.items():
            summary[n][model]=[]
            for j,t in enumerate(TIMES):
                vals=[g["samples"][j] for g in group]
                summary[n][model].append({
                    "time":t,"median_edges":float(np.median([v["edges"] for v in vals])),
                    "median_length_proxy":float(np.median([v["length_proxy"] for v in vals])),
                    "mean_values":[v["mean"] for v in vals]})
    dt_check={}
    for model in ("allen_cahn","cahn_hilliard"):
        dt_check[model]={str(dt):run(64,model,0,dt=dt,final_time=1.0)[-1]
                         for dt in (0.002,0.001)}
    ch_drift=max(abs(v["mean"]) for n in runs.values()
                 for r in n["cahn_hilliard"] for v in r["samples"])
    print(json.dumps({"experiment":"Ω-BOUNDARY-PHASE-014","grid_sizes":GRIDS,
      "domain_length":L,"dt":DT,"final_time":T,"seeds":SEEDS,
      "initial_noise_sd":0.08,"initial_correlation_length":1.0,
      "models":{"allen_cahn":"du/dt = lap(u) + u - u^3",
                "cahn_hilliard":"du/dt = lap(-lap(u) - u + u^3)"},
      "summary":summary,"runs":runs,"dt_refinement_N64_seed0":dt_check,
      "checks":{"max_abs_Cahn_Hilliard_mean":float(ch_drift)},
      "metric":"periodic nearest-neighbour sign-changing edge count; length proxy = edges*dx",
      "limitations":["Two seeds per grid are exploratory only.",
        "Different grid sizes use same noise distribution and physical smoothing length, not identical pixelwise initial arrays.",
        "Manhattan edge length has orientation bias and is not a sub-grid contour estimator.",
        "No material calibration; equations are dimensionless.",
        "Grid trend is not fully converged, especially for Cahn-Hilliard at N=256."]},
      ensure_ascii=False,indent=2))

if __name__=="__main__": main()
