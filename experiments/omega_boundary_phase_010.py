#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-010: topology transitions in two-domain level sets.
Python 3 + NumPy. Analytic profile scan; not a material PDE solver.
"""
import json
import numpy as np

X = np.linspace(-12.0, 12.0, 24001)
DX = float(X[1] - X[0])
Q = 0.35
WIDTH = 1.0

def profile(separation=6.0, left_amp=1.0, right_amp=1.0):
    return (left_amp*np.exp(-((X+separation/2)/WIDTH)**2)
            + right_amp*np.exp(-((X-separation/2)/WIDTH)**2))

def roots(y, level=Q):
    z = y-level
    ix = np.where(z[:-1]*z[1:] < 0)[0]
    out = []
    for i in ix:
        out.append(float(X[i] - z[i]*(X[i+1]-X[i])/(z[i+1]-z[i])))
    return out

def count(sep, a=1.0, b=1.0):
    return len(roots(profile(sep, a, b)))

separations = [0.5,1,1.5,2,2.5,2.6,2.64,2.65,2.7,2.8,2.9,3,3.5,4,4.5,5,6,7,8,10]
sep_scan = [{"separation":s,"count":count(s),"roots":roots(profile(s))} for s in separations]
# For symmetric equal domains the topology transition occurs when the midpoint
# first falls below the fixed threshold. Solve midpoint value = Q by bisection.
lo, hi = 2.5, 2.7
for _ in range(80):
    mid=(lo+hi)/2
    center=float(profile(mid)[len(X)//2])
    if center > Q: lo=mid
    else: hi=mid
critical=(lo+hi)/2

amps=[0.1,0.2,0.3,0.34,0.35,0.36,0.4,0.5,0.6,0.75,1.0,1.25,1.5]
amp_scan=[{"weaker_domain_amplitude":a,"count":count(6,a,1),"roots":roots(profile(6,a,1))} for a in amps]
levels=[0.05,0.1,0.15,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.6,0.7,0.8,1.0]
threshold_scan=[{"threshold":q,"count":len(roots(profile(6),q))} for q in levels]
one= np.exp(-(X/WIDTH)**2)
result={
 "experiment":"Ω-BOUNDARY-PHASE-010",
 "model_class":"analytic 1D two-Gaussian superlevel-set topology scan",
 "grid":{"N":len(X),"xmin":-12,"xmax":12,"dx":DX},
 "fixed_parameters":{"threshold":Q,"width":WIDTH,"baseline_amplitudes":[1,1]},
 "baseline":{"separation":6,"count":count(6),"roots":roots(profile(6))},
 "separation_scan":sep_scan,
 "critical_separation":{"value":critical,"criterion":"midpoint profile equals threshold; symmetric equal-amplitude domains"},
 "amplitude_scan":amp_scan,
 "threshold_scan":threshold_scan,
 "one_domain_control":{"count":len(roots(one,Q)),"roots":roots(one,Q)},
 "interpretation":"Two separated domains yield four crossings; merged superlevel region yields two. The count is a property of this chosen profile, threshold and geometry, not a universal physical law.",
 "limitations":["No time-dependent PDE is integrated.","No calibrated material law or laboratory data are used.","A tangential threshold contact is a topology transition and may not be counted by strict sign-change root detection exactly at the critical point.","The amplitude scan changes one domain strength while keeping the other fixed."]
}
print(json.dumps(result,ensure_ascii=False,indent=2))
