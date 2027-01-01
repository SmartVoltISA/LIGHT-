import numpy as np
import pandas as pd
from scipy.signal import find_peaks
import json

# Ω-FIELD v0.7 — corrected Strang split-step implementation.
L, N, dt, T = 80.0, 2048, 0.002, 24.0
dx = 2*L/N
x = np.linspace(-L, L-dx, N)
k = 2*np.pi*np.fft.fftfreq(N, d=dx)
# Each side applies a HALF kinetic step: exp(-i*k^2*dt/4).
kin_half = np.exp(-0.25j*(k**2)*dt)
sigma = 2.0
sample_every = 20

def soliton(eta, x0, velocity, phase=0.0):
    return eta/np.cosh(eta*(x-x0))*np.exp(1j*(velocity*(x-x0)+phase))

def measure(psi, reference_centers):
    density = np.abs(psi)**2
    values = []
    for center in reference_centers:
        mask = np.abs(x-center) <= 5.0
        mass = float(np.sum(density[mask])*dx)
        centroid = float(np.sum(x[mask]*density[mask])*dx/mass) if mass > 1e-12 else float("nan")
        peak = float(np.max(density[mask]))
        values.append((mass, centroid, peak))
    return values

def run(kind, V0, phase=0.0):
    potential = V0*np.exp(-(x/sigma)**2)
    if kind == "single":
        psi = soliton(0.55, -9.0, 1.0)
    else:
        psi = soliton(0.55, -9.0, 1.0) + soliton(0.8, 9.0, -1.0, phase)
    initial_mass = float(np.sum(np.abs(psi)**2)*dx)
    rows = []
    for step in range(int(round(T/dt))+1):
        if step % sample_every == 0:
            t = step*dt
            centers = [-9.0+t] if kind == "single" else [-9.0+t, 9.0-t]
            m = measure(psi, centers)
            density = np.abs(psi)**2
            peaks, _ = find_peaks(density, height=max(density.max()*0.08, 1e-8),
                                  distance=int(1.0/dx))
            top = sorted(peaks, key=lambda q: density[q], reverse=True)[:3]
            rows.append({
                "kind":kind, "V0":V0, "phase":phase if kind=="pair" else 0.0, "t":t,
                "mass_total":float(np.sum(density)*dx),
                "mass_window_1":m[0][0], "center_window_1":m[0][1], "peak_window_1":m[0][2],
                "mass_window_2":m[1][0] if len(m)>1 else np.nan,
                "center_window_2":m[1][1] if len(m)>1 else np.nan,
                "peak_window_2":m[1][2] if len(m)>1 else np.nan,
                "peak_positions":"/".join(f"{x[q]:.5f}" for q in sorted(top))
            })
        if step == int(round(T/dt)):
            break
        # Strang: half linear -> full potential/nonlinear -> half linear.
        psi = np.fft.ifft(np.fft.fft(psi)*kin_half)
        psi *= np.exp(-1j*(potential-np.abs(psi)**2)*dt)
        psi = np.fft.ifft(np.fft.fft(psi)*kin_half)
    final_mass = float(np.sum(np.abs(psi)**2)*dx)
    return pd.DataFrame(rows), {
        "kind":kind, "V0":V0, "phase":phase if kind=="pair" else 0.0,
        "mass_initial":initial_mass, "mass_final":final_mass,
        "mass_drift_pct":100*(final_mass-initial_mass)/initial_mass
    }

tracks, summaries = [], []
for V0 in (0.2, 0.8):
    for kind, phase in (("single",0.0), ("pair",0.0), ("pair",np.pi)):
        frame, summary = run(kind,V0,phase)
        tracks.append(frame); summaries.append(summary)

pd.concat(tracks, ignore_index=True).to_csv("omega_field_v07_tracks.csv", index=False)
pd.DataFrame(summaries).to_csv("omega_field_v07_summary.csv", index=False)
with open("omega_field_v07_metadata.json","w") as f:
    json.dump({"version":"0.7","N":N,"dt":dt,"T":T,"domain":[-L,L],
               "potential":"V0*exp(-(x/2)^2)",
               "tracking":"time-resolved density peaks and mass/centroid in +/-5 windows around free-flight reference centers",
               "caveat":"window mass is not pure radiation; the reference windows can miss strongly displaced structures"},f,indent=2)
