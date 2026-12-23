#!/usr/bin/env python3
"""OMEGA-LIGHT-006: perturbation-size threshold by structural location."""
import argparse,json
import numpy as np
def run_case(target,fraction,phase,seed,gamma=0.25,n=128,dt=0.02,tf=8.0,tp=8.0):
    rng=np.random.default_rng(seed)
    z=np.ones(n,dtype=np.complex128)+0.01*(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(2)
    lin=np.exp(-1j*(-2*np.cos(2*np.pi*np.fft.fftfreq(n)))*dt/2)
    def step(x):
        x=np.fft.ifft(np.fft.fft(x)*lin); x*=np.exp(1j*gamma*np.abs(x)**2*dt)
        return np.fft.ifft(np.fft.fft(x)*lin)
    def den(x):
        d=np.abs(x)**2; return d/d.sum()
    for _ in range(round(tf/dt)): z=step(z)
    ref=z.copy(); y=z.copy(); d=den(z); count=max(1,round(n*fraction))
    if target=="peak": ix=np.argsort(d)[-count:]
    elif target=="trough": ix=np.argsort(d)[:count]
    elif target=="boundary": ix=np.argsort(np.abs(np.roll(d,-1)-np.roll(d,1)))[-count:]
    elif target=="random": ix=rng.choice(n,size=count,replace=False)
    else: raise ValueError(target)
    y[ix]*=np.exp(1j*phase)
    for _ in range(round(tp/dt)): ref=step(ref); y=step(y)
    return float(np.corrcoef(den(y),den(ref))[0,1])
def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",default="structural_perturbation_threshold_006_results.json"); a=p.parse_args()
    targets=["peak","trough","boundary","random"]; fractions=[.01,.05,.1,.2,.4]; phases=[.25,1.,2.]; seeds=range(4)
    runs=[]
    for t in targets:
      for f in fractions:
       for ph in phases:
        for s in seeds: runs.append(dict(target=t,fraction=f,phase_rad=ph,seed=s,gamma=.25,correlation=run_case(t,f,ph,s)))
    controls=[]
    for t in targets:
      for f in [.05,.2,.4]:
       for s in seeds: controls.append(dict(target=t,fraction=f,phase_rad=1.,seed=s,gamma=0.,correlation=run_case(t,f,1.,s,gamma=0.)))
    out=dict(experiment="OMEGA-LIGHT-STRUCTURAL-PERTURBATION-THRESHOLD-006",model="1D periodic focusing DNLS; Strang split-step Fourier",
      parameters=dict(n_sites=128,coupling=1.,gamma=.25,dt=.02,formation_time=8.,post_kick_time=8.,fractions=fractions,phase_kicks_rad=phases,seeds=list(seeds),initial_noise_scale=.01),
      nonlinear_runs=runs,linear_negative_controls=controls)
    with open(a.output,"w",encoding="utf-8") as f: json.dump(out,f,indent=2)
    print("Wrote",a.output,len(runs),"nonlinear and",len(controls),"control runs")
if __name__=="__main__": main()
