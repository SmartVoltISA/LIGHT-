#!/usr/bin/env python3
"""OMEGA-BOUNDARY-IDENTITY-005 synthetic field-to-response study; NumPy required."""
import json
from pathlib import Path
import numpy as np
X=np.linspace(-6.,6.,6001)
def field(t,n):
    centers={1:[0.],2:[-1.,1.+.35*t],3:[-2.,0.,2.+.25*t],4:[-3.,-1.,1.,3.+.2*t]}[n]
    return sum((1.-.08*i)*np.exp(-((X-c)**2)/(2*.75**2)) for i,c in enumerate(centers))
def response(f,k):
    if k=="linear": return f
    if k=="saturating": return 1.-np.exp(-f)
    if k=="cooperative": return 1./(1.+np.exp(-8.*(f-.35)))
def crossings(y,q):
    d=y-q; ids=np.where(d[:-1]*d[1:]<0)[0]
    return [float(X[i]-d[i]*(X[i+1]-X[i])/(d[i+1]-d[i])) for i in ids]
def run():
    out={"id":"OMEGA-BOUNDARY-IDENTITY-005","classification":"synthetic computational model; not a physical experiment","primary_counts":{}}
    for k in ("linear","saturating","cooperative"):
        out["primary_counts"][k]={}
        peak=float(response(np.array([1.]),k)[0])
        for n in (1,2,3,4):
            out["primary_counts"][k][str(n)]=[{"time":t,"crossing_count":len(crossings(response(field(t,n),k),.4*peak)),"positions":[round(v,6) for v in crossings(response(field(t,n),k),.4*peak)]} for t in (0.,1.,2.,3.,4.)]
    f=response(field(2.,2),"linear"); q=.4; rr=crossings(f,q); grad=np.gradient(f,X)
    out["passport"]=[{"position":round(z,6),"local_abs_gradient":round(float(np.interp(z,X,np.abs(grad))),6)} for z in rr]
    out["threshold_sensitivity"]={str(q):len(crossings(f,q)) for q in (.25,.35,.4,.45,.55)}
    noise={}
    for sigma in (0.,.002,.005,.01):
        raw=[]; filtered=[]
        for seed in range(20):
            y=f+np.random.default_rng(seed).normal(0,sigma,len(X))
            raw.append(len(crossings(y,.4)))
            filtered.append(len(crossings(np.convolve(y,np.ones(9)/9,mode="same"),.4)))
        noise[str(sigma)]={"raw_median":float(np.median(raw)),"raw_min":min(raw),"raw_max":max(raw),"filtered_median":float(np.median(filtered)),"filtered_min":min(filtered),"filtered_max":max(filtered)}
    out["noise_20_seeds"]=noise
    out["controls"]=["1–4 sources","three response mappings","five times","five thresholds","20 deterministic noise seeds","raw vs fixed 9-point moving average"]
    out["limitations"]=["1D level crossings are not automatically physical entities","no calibrated material law or laboratory data","four is not universal"]
    return out
if __name__=="__main__":
    data=run(); p=Path(__file__).parent/"results"/"omega_boundary_identity_005_results.json"; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n"); print(json.dumps(data,ensure_ascii=False,indent=2))
