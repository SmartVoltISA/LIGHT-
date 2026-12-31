#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-009: 1D dynamical PDE comparison.
Dependencies: numpy, scipy. Periodic domain. Synthetic parameters, not material calibration.
"""
import json
import numpy as np
from scipy.fft import fft, ifft, fftfreq

L, N = 24.0, 512
x = np.linspace(-L/2, L/2, N, endpoint=False)
dx = L/N
k = 2*np.pi*fftfreq(N, d=dx)
k2 = k*k

def interval(a, b, w):
    return 0.5*(np.tanh((x-a)/w)-np.tanh((x-b)/w))

def roots(y, level):
    z = y-level
    ids = np.where(z*np.roll(z, -1) < 0)[0]
    out = []
    for i in ids:
        j = (i+1) % N
        x0, x1 = x[i], (x[j] if j else x[0]+L)
        r = x0-z[i]*(x1-x0)/(z[j]-z[i])
        if r >= L/2: r -= L
        out.append(float(r))
    return sorted(out)

def run_ac(u, D, dt, steps):
    u = u.copy()
    for _ in range(steps):
        lap = (np.roll(u,1)-2*u+np.roll(u,-1))/dx**2
        u += dt*(D*lap-(u**3-u))
    return u

def run_ch(c, mobility, kappa, dt, steps):
    c = c.copy()
    den = 1 + dt*mobility*(k2+kappa*k2*k2)
    for _ in range(steps):
        c = np.real(ifft((fft(c)-dt*mobility*k2*fft(c**3))/den))
    return c

def run_diff(c, D, decay, base, dt, steps):
    c = c.copy()
    for _ in range(steps):
        lap = (np.roll(c,1)-2*c+np.roll(c,-1))/dx**2
        c += dt*(D*lap-decay*(c-base))
    return c

# Two smooth domains in a background.
phase0 = -1 + 2*(interval(-5,-2,.35)+interval(2,5,.35))
phase0 = np.clip(phase0,-1,1)
mag0 = phase0.copy()
density0 = .15 + .65*(interval(-5,-2,.45)+interval(2,5,.45))
density0 -= density0.mean()-.15
conc0 = .10 + .75*(interval(-5,-2,.50)+interval(2,5,.50))

models = {
 "phase_order_parameter": (run_ac(phase0,.15,.0005,3000), 0.0, phase0.mean()),
 "conserved_density_Cahn_Hilliard": (run_ch(density0,.05,.08,.00002,30000), .40, density0.mean()),
 "scalar_magnetization_Landau_relaxation": (run_ac(mag0,.08,.0005,3000), 0.0, mag0.mean()),
 "diffusion_reaction_concentration": (run_diff(conc0,.12,.015,.10,.0005,3000), .40, conc0.mean())
}
final = {}
for name,(y,q,m0) in models.items():
    final[name] = {
      "threshold":q, "interface_count":len(roots(y,q)),
      "positions":roots(y,q), "mean_initial":float(m0),
      "mean_final":float(y.mean()), "mean_change":float(y.mean()-m0),
      "min_final":float(y.min()), "max_final":float(y.max())
    }

# Time-count trajectories. Re-run sequentially to capture intermediate states.
def trajectory_ac(u,D,dt,steps):
    vals={0:len(roots(u,0.0))}
    for s in range(1,steps+1):
        uxx=(np.roll(u,1)-2*u+np.roll(u,-1))/dx**2
        u += dt*(D*uxx-(u**3-u))
        if s in (500,1500,3000): vals[s]=len(roots(u,0.0))
    return vals
def trajectory_ch(c):
    dt,mob,kappa=.00002,.05,.08
    den=1+dt*mob*(k2+kappa*k2*k2); vals={0:len(roots(c,.4))}
    for s in range(1,30001):
        c=np.real(ifft((fft(c)-dt*mob*k2*fft(c**3))/den))
        if s in (5000,15000,30000): vals[s]=len(roots(c,.4))
    return vals
def trajectory_diff(c):
    vals={0:len(roots(c,.4))}
    for s in range(1,3001):
        lap=(np.roll(c,1)-2*c+np.roll(c,-1))/dx**2
        c += .0005*(.12*lap-.015*(c-.10))
        if s in (500,1500,3000): vals[s]=len(roots(c,.4))
    return vals

trajectories={
 "phase_order_parameter":trajectory_ac(phase0.copy(),.15,.0005,3000),
 "scalar_magnetization_Landau_relaxation":trajectory_ac(mag0.copy(),.08,.0005,3000),
 "conserved_density_Cahn_Hilliard":trajectory_ch(density0.copy()),
 "diffusion_reaction_concentration":trajectory_diff(conc0.copy())
}

# One-domain controls: each gives two crossings under the same threshold convention.
single_phase=-1+2*interval(-5,-2,.35)
single_density=.15+.65*interval(-5,-2,.45); single_density-=single_density.mean()-.15
single_conc=.10+.75*interval(-5,-2,.50)
controls={
 "phase_order_parameter":len(roots(run_ac(single_phase,.15,.0005,3000),0)),
 "conserved_density_Cahn_Hilliard":len(roots(run_ch(single_density,.05,.08,.00002,30000),.4)),
 "scalar_magnetization_Landau_relaxation":len(roots(run_ac(single_phase,.08,.0005,3000),0)),
 "diffusion_reaction_concentration":len(roots(run_diff(single_conc,.12,.015,.10,.0005,3000),.4))
}
result={
 "experiment":"Ω-BOUNDARY-PHASE-009","date":"2026-12-31",
 "model_class":"synthetic 1D dynamical PDE comparison",
 "grid":{"N":N,"domain_periodic":[-12,12],"dx":dx},
 "final_states":final,"interface_count_trajectories":trajectories,
 "single_domain_controls":controls,
 "equations":{
  "phase":"u_t = D u_xx - (u^3-u) (Allen-Cahn-type nonconserved scalar)",
  "density":"c_t = M d_xx(c^3-c-kappa*c_xx) (Cahn-Hilliard conserved scalar)",
  "magnetization":"m_t = D_m m_xx - (m^3-m) (scalar Landau relaxational proxy, not LLG micromagnetics)",
  "concentration":"c_t = D c_xx - gamma(c-c_base) (diffusion plus linear relaxation/sink)"
 },
 "limitations":[
  "All coefficients and initial profiles are synthetic, not calibrated to a material.",
  "Magnetization is a scalar relaxational order parameter, not vector Landau-Lifshitz-Gilbert dynamics.",
  "The phase and magnetic scalar equations share Allen-Cahn-type mathematics; this comparison does not establish physical equivalence.",
  "Cahn-Hilliard conserves the spatial mean under periodic boundaries; diffusion-reaction does not.",
  "Periodic boundary conditions are computational convenience and not a claim about a physical sample.",
  "Four interfaces are not universal: they depend on two-domain initial topology and chosen thresholds."
 ]
}
print(json.dumps(result,ensure_ascii=False,indent=2))
