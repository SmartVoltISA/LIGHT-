"""
Ω-FIELD v0.6 — high-resolution perturbation check with single-soliton controls.

Equation:
 i psi_t = -1/2 psi_xx + V0 exp(-(x/2)^2) psi - |psi|^2 psi

Runs:
- Single soliton eta=0.55, velocity +1 through the localized potential.
- Two-soliton collision eta=(0.55,0.80), velocities (+1,-1), phases 0 and pi.
- V0 in {0,0.2,0.4,0.8}.
Grid N=2048, dt=0.002, T=24, periodic domain [-80,80).

Dependencies: numpy, pandas, scipy.
"""
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

L, N, DT, T, SIGMA = 80.0, 2048, 0.002, 24.0, 2.0
x = np.linspace(-L, L, N, endpoint=False)
dx = x[1]-x[0]
k = 2*np.pi*np.fft.fftfreq(N, d=dx)

def hamiltonian(psi, potential):
    derivative = np.fft.ifft(1j*k*np.fft.fft(psi))
    density = np.abs(psi)**2
    return float(np.sum(0.5*np.abs(derivative)**2
                        - 0.5*density**2 + potential*density)*dx)

def fit_profile(density, expected):
    mask = np.abs(x-expected) < 5.0
    xx, yy = x[mask], density[mask]
    peak = xx[np.argmax(yy)]
    def residual(p):
        eta, center, scale = p
        z = np.clip(eta*(xx-center), -40, 40)
        return scale*(eta/np.cosh(z))**2-yy
    fit = least_squares(
        residual, [0.7, peak, 1.0],
        bounds=([0.1, expected-5, 0.2], [2.0, expected+5, 2.0])
    )
    eta, center, scale = fit.x
    error = np.sqrt(np.sum(residual(fit.x)**2) /
                    (np.sum(yy**2)+1e-30))
    return eta, center, error

def evolve(psi, potential):
    mass0 = float(np.sum(np.abs(psi)**2)*dx)
    h0 = hamiltonian(psi, potential)
    half = np.exp(-0.5j*(k**2/2)*DT)
    for _ in range(int(round(T/DT))):
        psi = np.fft.ifft(np.fft.fft(psi)*half)
        psi *= np.exp(-1j*(potential-np.abs(psi)**2)*DT)
        psi = np.fft.ifft(np.fft.fft(psi)*half)
    massf = float(np.sum(np.abs(psi)**2)*dx)
    hf = hamiltonian(psi, potential)
    return psi, 100*(massf-mass0)/mass0, 100*(hf-h0)/abs(h0)

rows = []
for V0 in [0.0, 0.2, 0.4, 0.8]:
    potential = V0*np.exp(-(x/SIGMA)**2)

    # Single-soliton control: eta=0.55, starts at x=-9 and moves right.
    single = 0.55/np.cosh(0.55*(x+9))*np.exp(1j*x)
    psi, md, hd = evolve(single, potential)
    eta, center, error = fit_profile(np.abs(psi)**2, 15.0)
    rows.append({
        "kind": "single_control", "V0": V0, "phase_rad": np.nan,
        "eta_plus": eta, "center_plus": center, "profile_error_plus": error,
        "eta_minus": np.nan, "center_minus": np.nan,
        "profile_error_minus": np.nan,
        "mass_drift_pct": md, "hamiltonian_drift_pct": hd
    })

    for phase in [0.0, np.pi]:
        pair = (0.55/np.cosh(0.55*(x+9))*np.exp(1j*x)
                + 0.80/np.cosh(0.80*(x-9))*np.exp(1j*(-x+phase)))
        psi, md, hd = evolve(pair, potential)
        plus = fit_profile(np.abs(psi)**2, 15.0)
        minus = fit_profile(np.abs(psi)**2, -15.0)
        rows.append({
            "kind": "two_soliton_collision", "V0": V0, "phase_rad": phase,
            "eta_plus": plus[0], "center_plus": plus[1],
            "profile_error_plus": plus[2],
            "eta_minus": minus[0], "center_minus": minus[1],
            "profile_error_minus": minus[2],
            "mass_drift_pct": md, "hamiltonian_drift_pct": hd
        })

results = pd.DataFrame(rows)
results.to_csv("omega_field_v06_high_resolution_controls.csv", index=False)
print(results.to_string(index=False))
