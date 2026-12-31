#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-007: grid/time-step convergence audit. Requires NumPy."""
import json
from pathlib import Path
import numpy as np
D, FINAL_TIME = 0.15, 20.0

def simulate(n=401, dt=0.002):
    x=np.linspace(-12.0,12.0,n); dx=x[1]-x[0]
    m=-np.ones(n)
    for step in range(round(FINAL_TIME/dt)):
        t=step*dt
        h=0.55*np.exp(-((x+3.0)**2)/2)+0.55*np.exp(-((x-(3.0+0.05*t))**2)/2)
        lap=np.empty_like(m)
        lap[1:-1]=(m[2:]-2*m[1:-1]+m[:-2])/dx**2
        lap[0]=2*(m[1]-m[0])/dx**2; lap[-1]=2*(m[-2]-m[-1])/dx**2
        m += dt*(D*lap-(m**3-m)+h)
    if not np.all(np.isfinite(m)): raise FloatingPointError("Non-finite state")
    ids=np.where(m[:-1]*m[1:]<0)[0]
    roots=np.array([x[i]-m[i]*dx/(m[i+1]-m[i]) for i in ids])
    grad=np.gradient(m,x)
    hf=0.55*np.exp(-((x+3.0)**2)/2)+0.55*np.exp(-((x-(3.0+0.05*FINAL_TIME))**2)/2)
    ed=0.5*D*grad**2+0.25*(m*m-1)**2-hf*m
    slopes=[]; energies=[]
    for r in roots:
        slopes.append(float(np.interp(r,x,np.abs(grad))))
        mask=(x>=r-0.8)&(x<=r+0.8)
        energies.append(float(np.trapezoid(ed[mask],x[mask])))
    return {"n":n,"dt":dt,"dx":float(dx),"roots":roots.tolist(),"slopes":slopes,"energies":energies}

def main():
    runs=[simulate(201,.004),simulate(401,.002),simulate(801,.0005)]
    ref=np.array(runs[-1]["roots"]); grid=[]
    for z in runs:
        rr=np.array(z["roots"])
        grid.append({"grid_points":z["n"],"dx":z["dx"],"dt":z["dt"],
          "boundary_count":len(rr),"max_root_error_vs_801":float(np.max(np.abs(rr-ref))),
          "root_positions":[round(float(v),8) for v in rr],
          "gradient_values":[round(v,6) for v in z["slopes"]],
          "local_model_energy":[round(v,6) for v in z["energies"]]})
    tr=[simulate(401,.002),simulate(401,.001)]
    td=float(np.max(np.abs(np.array(tr[0]["roots"])-np.array(tr[1]["roots"]))))
    result={"id":"OMEGA-BOUNDARY-PHASE-007",
      "classification":"synthetic phase-field numerical convergence audit; not a physical experiment",
      "equation":"dm/dt = D*d²m/dx² - (m³-m) + h(x,t)",
      "fixed_parameters":{"domain":[-12,12],"D":D,"final_time":FINAL_TIME,"source_amplitude":.55,
        "source_width":1.0,"source_separation":6.0,"initial_state":"m=-1","boundary_condition":"zero-flux"},
      "grid_convergence":grid,
      "time_step_convergence":{"grid_points":401,"runs":[{"dt":z["dt"],"roots":[round(v,8) for v in z["roots"]]} for z in tr],
        "max_root_position_difference":td},
      "reference_run":{"grid_points":801,"dt":.0005,"boundary_count":len(ref),
        "root_positions":[round(float(v),8) for v in ref]},
      "stability_finding":"At 801 points dt=0.004 was unstable (overflow/NaN); dt=0.0005 restored finite results.",
      "limitations":["Abstract uncalibrated order parameter; no real material.","Model energy is not measured physical energy.",
        "Convergence supports four interfaces only in this selected model, not universal physical entities.",
        "No experimental measurement or calibrated constitutive relation."]}
    out=Path(__file__).parent/"results"/"omega_boundary_phase_007_results.json"
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__": main()
