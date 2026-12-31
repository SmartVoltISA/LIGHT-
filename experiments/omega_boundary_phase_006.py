#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-006: abstract Allen-Cahn phase-field model. Requires NumPy."""
import json
from pathlib import Path
import numpy as np

N, DT, STEPS, D = 401, 0.004, 5000, 0.15
X = np.linspace(-12, 12, N)
DX = X[1] - X[0]

def source(t, separation=6.0, amplitude=0.55, coupling=1.0):
    return coupling * (amplitude*np.exp(-((X+separation/2))**2/2)
        + amplitude*np.exp(-((X-(separation/2+0.05*t)))**2/2))

def simulate(separation=6.0, coupling=1.0, noise=0.0, seed=0):
    rng = np.random.default_rng(seed)
    m = -np.ones(N) + noise*rng.normal(size=N)
    for step in range(STEPS):
        h = source(step*DT, separation, coupling=coupling)
        lap = np.empty_like(m)
        lap[1:-1] = (m[2:] - 2*m[1:-1] + m[:-2])/DX**2
        lap[0] = 2*(m[1]-m[0])/DX**2
        lap[-1] = 2*(m[-2]-m[-1])/DX**2
        m += DT*(D*lap - (m**3-m) + h)
    ids = np.where(m[:-1]*m[1:] < 0)[0]
    roots = [float(X[i]-m[i]*DX/(m[i+1]-m[i])) for i in ids]
    return m, roots

def main():
    m, roots = simulate()
    grad = np.gradient(m, X)
    h = source(STEPS*DT)
    ed = 0.5*D*grad**2 + 0.25*(m*m-1)**2 - h*m
    passports = []
    for j, r in enumerate(roots):
        slope = float(np.interp(r, X, np.abs(grad)))
        mask = (X >= r-0.8) & (X <= r+0.8)
        passports.append({"id":f"B{j+1}", "position":round(r,5),
            "absolute_gradient":round(slope,5),
            "inverse_gradient_length":round(1/max(slope,1e-12),5),
            "model_energy_integral_pm0.8":round(float(np.trapezoid(ed[mask],X[mask])),5)})
    separation_scan = {}
    for sep in (4.,5.,5.5,6.,7.,8.):
        _, r = simulate(separation=sep)
        separation_scan[str(sep)] = {"count":len(r),"positions":[round(v,4) for v in r]}
    coupling_scan = {}
    for c in (.65,.8,1.,1.2,1.4):
        mm,r = simulate(coupling=c)
        coupling_scan[str(c)] = {"count":len(r),"m_min":round(float(mm.min()),4),
                                 "m_max":round(float(mm.max()),4)}
    noise_scan = {}
    for sigma in (0.,.005,.02):
        noise_scan[str(sigma)] = {"counts":[len(simulate(noise=sigma,seed=s)[1]) for s in range(3)]}
    result = {"id":"OMEGA-BOUNDARY-PHASE-006",
      "classification":"synthetic phase-field computational model; not a physical experiment",
      "equation":"dm/dt = D*d²m/dx² - (m³-m) + g*h(x,t)",
      "parameters":{"N":N,"domain":[-12,12],"dx":float(DX),"D":D,"dt":DT,
                    "steps":STEPS,"source_amplitude":.55,"source_width":1.0,
                    "separation":6.0,"coupling":1.0},
      "final_boundary_count":len(roots),"boundary_passports":passports,
      "separation_scan":separation_scan,"coupling_scan":coupling_scan,
      "initial_noise_scan":noise_scan,
      "limitations":["Abstract order parameter, not a calibrated material.",
        "Energy integral is model-defined, not measured physical energy.",
        "Zero crossings are model phase interfaces, not elementary particles."]}
    out=Path(__file__).parent/"results"/"omega_boundary_phase_006_results.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
