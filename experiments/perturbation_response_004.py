#!/usr/bin/env python3
"""OMEGA-LIGHT-PERTURBATION-RESPONSE-004: noise-formed DNLS pattern response."""
import argparse,json
from pathlib import Path
import numpy as np

def run_case(n=128,coupling=1.,gamma=.25,seed=0,dt=.01,formation_time=15.,post_time=15.,perturbation="local_phase",strength=1.):
    rng=np.random.default_rng(seed)
    state=np.ones(n,dtype=np.complex128)+.01*(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(2)
    k=2*np.pi*np.fft.fftfreq(n); linear=np.exp(-1j*(-2*coupling*np.cos(k))*dt/2)
    def step(z):
        z=np.fft.ifft(np.fft.fft(z)*linear)
        z=z*np.exp(1j*gamma*np.abs(z)**2*dt)
        return np.fft.ifft(np.fft.fft(z)*linear)
    def density(z):
        d=np.abs(z)**2; return d/d.sum()
    def pr(z):
        p=density(z); return float(1/np.sum(p*p))
    for _ in range(round(formation_time/dt)): state=step(state)
    formed=state.copy(); reference=formed.copy(); perturbed=formed.copy()
    ix=(np.arange(max(1,n//10))-max(1,n//10)//2)%n
    if perturbation=="local_phase": perturbed[ix]*=np.exp(1j*strength)
    elif perturbation=="local_amplitude": perturbed[ix]*=strength
    elif perturbation=="distributed_noise": perturbed+=strength*(rng.normal(size=n)+1j*rng.normal(size=n))/np.sqrt(2)
    elif perturbation=="global_phase": perturbed*=np.exp(1j*strength)
    else: raise ValueError("unknown perturbation")
    norm_after=float(np.sum(np.abs(perturbed)**2))
    c0=float(np.corrcoef(density(perturbed),density(reference))[0,1])
    for _ in range(round(post_time/dt)): reference=step(reference); perturbed=step(perturbed)
    return {"n":n,"coupling":coupling,"gamma":gamma,"seed":seed,"dt":dt,"formation_time":formation_time,"post_time":post_time,
      "perturbation":perturbation,"strength":strength,"formation_pr":pr(formed),"final_pr":pr(perturbed),
      "reference_final_pr":pr(reference),"initial_density_correlation":c0,
      "final_density_correlation":float(np.corrcoef(density(perturbed),density(reference))[0,1]),
      "post_intervention_norm_relative_drift":float(abs(np.sum(np.abs(perturbed)**2)-norm_after)/norm_after)}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--output",default="perturbation_response_004_results.json"); a=p.parse_args()
    cases=[("local_phase",.25),("local_phase",1.),("local_phase",2.),("local_amplitude",.5),("local_amplitude",.1),("distributed_noise",.01),("distributed_noise",.1),("global_phase",1.)]
    nonlinear=[run_case(seed=i,perturbation=k,strength=s) for k,s in cases for i in range(4)]
    controls=[run_case(gamma=0.,seed=i,perturbation=k,strength=s) for k,s in [("local_phase",1.),("local_amplitude",.5),("distributed_noise",.1)] for i in range(4)]
    out={"experiment":"OMEGA-LIGHT-PERTURBATION-RESPONSE-004","model":"1D periodic focusing DNLS; Strang split-step Fourier",
      "design":{"n":128,"coupling":1.,"gamma_nonlinear":.25,"gamma_negative_control":0.,"seeds_per_condition":4,"dt":.01,"formation_time":15.,"post_intervention_time":15.,"background_amplitude":1.,"initial_noise_scale":.01,"intervention_region_fraction":.1,
      "norm_drift_reference":"immediately after intervention; intentional norm changes from amplitude/noise kicks excluded"},
      "nonlinear_runs":nonlinear,"linear_negative_control_runs":controls}
    Path(a.output).write_text(json.dumps(out,indent=2),encoding="utf-8")
if __name__=="__main__": main()
