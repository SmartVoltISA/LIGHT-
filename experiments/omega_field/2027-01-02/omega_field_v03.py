"""
Ω-FIELD v0.3 — nonlinear frequency interaction
Equation:
    i psi_t = -1/2 psi_xx - g |psi|^2 psi
Numerical method: split-step Fourier (periodic domain).

Experiments:
- 3-component localized wave packet
- aligned versus random initial phases
- g = 0, 0.5, 1, 2
- 8 random seeds per phase regime
- analytic bright-soliton validation
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

L, N = 40.0, 1024
x = np.linspace(-L, L, N, endpoint=False)
dx = x[1] - x[0]
k = 2*np.pi*np.fft.fftfreq(N, d=dx)
dt, T = 0.002, 8.0
nsteps = int(round(T/dt))
sample_times = [0, 1, 2, 4, 6, 8]
sample_steps = {int(round(t/dt)): t for t in sample_times}

def mass(psi):
    return float(np.sum(np.abs(psi)**2)*dx)

def diagnostics(psi, radius=5.0):
    density = np.abs(psi)**2
    total = mass(psi)
    local = float(density[np.abs(x)<radius].sum()*dx)
    ipr = float(np.sum(density**2)*dx/(total**2+1e-30))
    spectrum = np.abs(np.fft.fft(psi))**2
    sk = spectrum.sum()+1e-30
    mean_k = float(np.sum(spectrum*k)/sk)
    bandwidth = float(np.sqrt(np.sum(spectrum*(k-mean_k)**2)/sk))
    return total, 100*local/total, ipr, bandwidth

def evolve(psi0, g):
    psi = psi0.astype(complex).copy()
    half_linear = np.exp(-0.5j*(k**2/2)*dt)
    m0 = mass(psi)
    rows = []
    for step in range(nsteps+1):
        if step in sample_steps:
            t = sample_steps[step]
            m, local, ipr, bw = diagnostics(psi)
            rows.append((t, g, m, 100*(m-m0)/m0, local, ipr, bw))
        if step == nsteps:
            break
        psi = np.fft.ifft(np.fft.fft(psi)*half_linear)
        psi *= np.exp(1j*g*np.abs(psi)**2*dt)
        psi = np.fft.ifft(np.fft.fft(psi)*half_linear)
    return rows

def packet(seed, phase_mode, target_mass=2.0):
    rng = np.random.default_rng(seed)
    envelope = np.exp(-(x/3.0)**2)
    q = [-1.5, 0.0, 1.5]
    amps = [1.0, 0.8, 1.0]
    phases = np.zeros(3) if phase_mode=="aligned" else rng.uniform(0,2*np.pi,3)
    psi = envelope.astype(complex)*sum(
        amps[j]*np.exp(1j*(q[j]*x+phases[j])) for j in range(3)
    )
    return psi*np.sqrt(target_mass/mass(psi))

records = []
for phase_mode in ["aligned", "random"]:
    for seed in range(8):
        psi0 = packet(seed+1000, phase_mode)
        for g in [0.0, 0.5, 1.0, 2.0]:
            for row in evolve(psi0, g):
                records.append((phase_mode, seed, *row))

df = pd.DataFrame(records, columns=[
    "phase_mode","seed","time","g","mass","mass_drift_percent",
    "local_mass_percent","ipr","spectral_bandwidth"
])
df.to_csv("omega_field_v03_all_results.csv", index=False)

summary = df.groupby(["phase_mode","g","time"]).local_mass_percent.agg(
    median="median", minimum="min", maximum="max"
).reset_index()
summary.to_csv("omega_field_v03_summary.csv", index=False)

# Analytic bright soliton validation, independently run at finer dt.
dtv = 0.001
eta = 0.7
psi = (eta/np.cosh(eta*x)).astype(complex)
half_linear = np.exp(-0.5j*(k**2/2)*dtv)
validation = []
for step in range(int(round(8/dtv))+1):
    t = step*dtv
    if step in {0,1000,2000,4000,6000,8000}:
        exact = eta/np.cosh(eta*x)*np.exp(1j*(eta**2/2)*t)
        error = np.sqrt(np.sum(np.abs(psi-exact)**2)*dx /
                        (np.sum(np.abs(exact)**2)*dx))
        validation.append((t,error,mass(psi)))
    if step == int(round(8/dtv)):
        break
    psi = np.fft.ifft(np.fft.fft(psi)*half_linear)
    psi *= np.exp(1j*np.abs(psi)**2*dtv)
    psi = np.fft.ifft(np.fft.fft(psi)*half_linear)

pd.DataFrame(validation,columns=[
    "time","relative_L2_error","mass"
]).to_csv("omega_field_v03_soliton_validation.csv",index=False)

# Plot median trajectories and min-max ranges.
fig, axes = plt.subplots(1,2,figsize=(12,4.5))
for ax, phase_mode in zip(axes,["aligned","random"]):
    sub = summary[summary.phase_mode==phase_mode]
    for g in [0.0,0.5,1.0,2.0]:
        s = sub[sub.g==g]
        ax.plot(s.time,s["median"],marker="o",label=f"g={g}")
        ax.fill_between(s.time,s.minimum,s.maximum,alpha=.10)
    ax.set_title(f"{phase_mode.capitalize()} phases")
    ax.set_xlabel("Time")
    ax.set_ylabel("Mass inside |x| < 5 (%)")
    ax.set_ylim(0,105)
    ax.grid(True,alpha=.3)
    ax.legend()
fig.tight_layout()
fig.savefig("omega_field_v03_localization.png",dpi=160)
plt.show()
