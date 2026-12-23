#!/usr/bin/env python3
"""OMEGA-LIGHT-EDGE-ROBUSTNESS-007: temporary edge deletion and restoration."""
import argparse, json
from pathlib import Path
import numpy as np

def run_case(seed=0,target="random_edge",fraction=.10,n_sites=64,gamma=.25,dt=.01,formation_time=8.,damage_time=4.,recovery_time=4.):
    rng=np.random.default_rng(seed)
    state=np.ones(n_sites,dtype=np.complex128)+.01*(rng.normal(size=n_sites)+1j*rng.normal(size=n_sites))/np.sqrt(2)
    k=2*np.pi*np.fft.fftfreq(n_sites); half=np.exp(-1j*(-2*np.cos(k))*dt/2)
    def intact(z):
        z=np.fft.ifft(np.fft.fft(z)*half); z*=np.exp(1j*gamma*np.abs(z)**2*dt)
        return np.fft.ifft(np.fft.fft(z)*half)
    for _ in range(round(formation_time/dt)): state=intact(state)
    formed=state.copy(); density=np.abs(formed)**2; density/=density.sum()
    count=max(1,round(n_sites*fraction))
    if target=="trough_node":
        nodes=np.argsort(density)[:count]; edges=np.unique(np.r_[nodes,(nodes-1)%n_sites])
    elif target=="peak_node":
        nodes=np.argsort(density)[-count:]; edges=np.unique(np.r_[nodes,(nodes-1)%n_sites])
    elif target=="boundary_edge":
        edges=np.argsort(np.abs(np.roll(density,-1)-density))[-count:]
    elif target=="random_edge": edges=rng.choice(n_sites,size=count,replace=False)
    else: raise ValueError("Unknown target: "+target)
    weights=np.ones(n_sites); weights[edges]=0
    def rhs(z,w):
        az=np.roll(z,1)*np.roll(w,1)+np.roll(z,-1)*w
        return 1j*(az+gamma*np.abs(z)**2*z)
    def rk4(z,w,duration):
        for _ in range(round(duration/dt)):
            a=rhs(z,w); b=rhs(z+dt*a/2,w); c=rhs(z+dt*b/2,w); d=rhs(z+dt*c,w)
            z+=dt*(a+2*b+2*c+d)/6
        return z
    damaged=rk4(formed.copy(),weights,damage_time)
    recovered=rk4(damaged.copy(),np.ones(n_sites),recovery_time)
    reference=rk4(formed.copy(),np.ones(n_sites),damage_time+recovery_time)
    def rho(z):
        q=np.abs(z)**2; return q/q.sum()
    def pr(z):
        q=rho(z); return float(1/np.sum(q*q))
    return {"seed":seed,"target":target,"fraction":fraction,"cut_edge_count":int(len(edges)),
      "formation_pr":pr(formed),"damaged_pr":pr(damaged),"recovered_pr":pr(recovered),"reference_pr":pr(reference),
      "damaged_density_correlation":float(np.corrcoef(rho(damaged),rho(reference))[0,1]),
      "recovered_density_correlation":float(np.corrcoef(rho(recovered),rho(reference))[0,1]),
      "recovery_norm_relative_drift":float(abs(np.sum(abs(recovered)**2)-np.sum(abs(formed)**2))/np.sum(abs(formed)**2))}
def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",default="edge_robustness_007_results.json"); a=p.parse_args()
    targets=["random_edge","trough_node","peak_node","boundary_edge"]; fractions=[.02,.08,.16,.25]
    runs=[run_case(seed=s,target=t,fraction=f) for t in targets for f in fractions for s in range(4)]
    summary=[]
    for t in targets:
      for f in fractions:
        g=[r for r in runs if r["target"]==t and r["fraction"]==f]
        summary.append({"target":t,"fraction":f,"mean_recovered_correlation":float(np.mean([r["recovered_density_correlation"] for r in g])),"max_norm_drift":max(r["recovery_norm_relative_drift"] for r in g)})
    data={"experiment":"OMEGA-LIGHT-EDGE-ROBUSTNESS-007","parameters":{"N":64,"gamma":.25,"dt":.01,"formation":8,"damage":4,"recovery":4,"seeds":4},"runs":runs,"summary":summary}
    Path(a.output).write_text(json.dumps(data,indent=2),encoding="utf-8")
if __name__=="__main__": main()
