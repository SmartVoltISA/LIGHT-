#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-008: synthetic cross-domain interface comparison.
Requires numpy and scipy. Profiles are phenomenological, not calibrated material models.
"""
import json
import numpy as np
from scipy.ndimage import gaussian_filter1d

x = np.linspace(-12, 12, 12001)
dx = x[1] - x[0]

def pair(sep, width, amp):
    return amp * (np.exp(-((x-sep/2)/width)**2) + np.exp(-((x+sep/2)/width)**2))

profiles = {
    "phase_order_parameter": np.tanh((pair(6, 1.0, .72)-.22)*3.0),
    "density": .12 + pair(6, 1.25, .75),
    "magnetization": np.tanh((pair(6, 1.0, .8)-.20)*2.8),
    "concentration": .04 + pair(6, 1.65, .8),
}
levels = {"phase_order_parameter": 0.0, "density": .40,
          "magnetization": 0.0, "concentration": .40}

def crossings(y, q):
    z = y-q
    ii = np.where(z[:-1]*z[1:] < 0)[0]
    return [float(x[i]-z[i]*(x[i+1]-x[i])/(z[i+1]-z[i])) for i in ii]

baseline, threshold_sensitivity = {}, {}
for name, y in profiles.items():
    q = levels[name]
    rr = crossings(y, q)
    grad = np.gradient(y, dx)
    slopes = [float(abs(np.interp(r, x, grad))) for r in rr]
    baseline[name] = {
        "threshold": q, "interface_count": len(rr), "positions": rr,
        "abs_gradient_at_interfaces": slopes,
        "local_width_proxy_2_over_gradient": [float(2/s) for s in slopes],
        "profile_min": float(y.min()), "profile_max": float(y.max())
    }
    if name in ("phase_order_parameter", "magnetization"):
        qs = np.linspace(-.9, .9, 19)
    else:
        base = .12 if name == "density" else .04
        qs = base + np.linspace(.05, .95, 19)*(float(y.max())-base)
    threshold_sensitivity[name] = [
        {"threshold": float(qv), "count": len(crossings(y, float(qv)))} for qv in qs
    ]

rng = np.random.default_rng(20261231)
noise = {}
for name, y in profiles.items():
    q = levels[name]
    noise[name] = {}
    for sd in [0, .002, .005, .01, .02]:
        raw, smooth = [], []
        for _ in range(30):
            yn = y + rng.normal(0, sd, size=y.size)
            raw.append(len(crossings(yn, q)))
            smooth.append(len(crossings(gaussian_filter1d(yn, 2), q)))
        noise[name][str(sd)] = {
            "raw_median": float(np.median(raw)), "raw_min": int(min(raw)), "raw_max": int(max(raw)),
            "smoothed_median": float(np.median(smooth)),
            "smoothed_min": int(min(smooth)), "smoothed_max": int(max(smooth))
        }

controls = {}
for name in profiles:
    if name in ("phase_order_parameter", "magnetization"):
        yc, q = np.tanh((np.exp(-(x/1.1)**2)-.22)*3), 0.0
    elif name == "density":
        yc, q = .12 + .75*np.exp(-(x/1.25)**2), .40
    else:
        yc, q = .04 + .8*np.exp(-(x/1.65)**2), .40
    controls[name] = {"interface_count": len(crossings(yc, q))}

result = {
    "experiment": "Ω-BOUNDARY-PHASE-008", "date": "2026-12-31",
    "model_class": "synthetic phenomenological 1D comparison",
    "grid": {"N": len(x), "xmin": -12, "xmax": 12, "dx": float(dx)},
    "definitions": {
        "phase_order_parameter": "bistable scalar order parameter; Allen–Cahn/Landau-type interpretation only",
        "density": "positive density-like profile; no mass-conserving PDE solved",
        "magnetization": "signed scalar magnetization-like order parameter; no microscopic spin or magnetostatic simulation",
        "concentration": "broadened concentration-like profile; no time-dependent diffusion PDE solved"
    },
    "baseline": baseline, "threshold_sensitivity": threshold_sensitivity,
    "noise_robustness_30_seeds": noise, "single_domain_controls": controls,
    "limitations": [
        "Profiles are constructed analytically; this is not a simulation of calibrated materials.",
        "Density and concentration are represented by profiles, not Cahn–Hilliard or diffusion PDE integrations.",
        "Magnetization is a scalar order parameter, not a vector micromagnetic field.",
        "Four crossings arise from two separated localized domains and the selected threshold; they are not four universal physical boundary types.",
        "2/|gradient| is a local width proxy, not a standardized interface width."
    ]
}
print(json.dumps(result, ensure_ascii=False, indent=2))
