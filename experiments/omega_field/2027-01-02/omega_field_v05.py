"""
Ω-FIELD v0.5 — robustness under a localized external perturbation.

Equation:
    i psi_t = -1/2 psi_xx + V(x) psi - |psi|^2 psi
    V(x) = V0 * exp(-(x/sigma)^2)

This is a screening experiment for breaking the integrable NLS dynamics.
The reported outside-window mass is NOT automatically radiation: it also
contains the ordinary tails of the fitted soliton profiles.

Grid: [-80,80), N=1024, dt=0.004, T=24, sigma=2.
Cases: V0 in {0, .05, .1, .2, .4, .8, 1.2}; phase in {0, pi/2, pi}
for V0 <= .2, and {0, pi} for larger V0.

Dependencies: numpy, pandas, scipy, matplotlib.
"""
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
import matplotlib.pyplot as plt

L, N, DT, T, SIGMA = 80.0, 1024, 0.004, 24.0, 2.0
x = np.linspace(-L, L, N, endpoint=False)
dx = x[1]-x[0]
k = 2*np.pi*np.fft.fftfreq(N, d=dx)

def hamiltonian(psi, potential):
    derivative = np.fft.ifft(1j*k*np.fft.fft(psi))
    density = np.abs(psi)**2
    return float(np.sum(0.5*np.abs(derivative)**2
                        - 0.5*density**2 + potential*density)*dx)

def fit_soliton(density, expected_center):
    mask = np.abs(x-expected_center) < 5.0
    xx, yy = x[mask], density[mask]
    peak = xx[np.argmax(yy)]

    def residual(params):
        eta, center, scale = params
        z = np.clip(eta*(xx-center), -40, 40)
        return scale*(eta/np.cosh(z))**2-yy

    fit = least_squares(
        residual, [0.7, peak, 1.0],
        bounds=([0.1, expected_center-5, 0.2],
                [2.0, expected_center+5, 2.0])
    )
    eta, center, scale = fit.x
    error = np.sqrt(np.sum(residual(fit.x)**2) /
                    (np.sum(yy**2)+1e-30))
    return eta, center, scale, error

def simulate(V0, phase):
    potential = V0*np.exp(-(x/SIGMA)**2)
    psi = (0.55/np.cosh(0.55*(x+9))*np.exp(1j*x)
           + 0.80/np.cosh(0.80*(x-9))*np.exp(1j*(-x+phase)))
    mass0 = float(np.sum(np.abs(psi)**2)*dx)
    h0 = hamiltonian(psi, potential)
    half_linear = np.exp(-0.5j*(k**2/2)*DT)

    for _ in range(int(round(T/DT))):
        psi = np.fft.ifft(np.fft.fft(psi)*half_linear)
        psi *= np.exp(-1j*(potential-np.abs(psi)**2)*DT)
        psi = np.fft.ifft(np.fft.fft(psi)*half_linear)

    density = np.abs(psi)**2
    # At T=24 the unperturbed centers would be +15 and -15.
    fit1 = fit_soliton(density, 15.0)
    fit2 = fit_soliton(density, -15.0)

    outside = np.ones_like(x, dtype=bool)
    for fit in (fit1, fit2):
        outside &= np.abs(x-fit[1]) > 5.0
    outside_mass = float(np.sum(density[outside])*dx)
    massf = float(np.sum(density)*dx)
    hf = hamiltonian(psi, potential)

    return {
        "V0": V0, "phase_rad": phase,
        "eta_out_plus": fit1[0], "center_out_plus": fit1[1],
        "profile_error_plus": fit1[3],
        "eta_out_minus": fit2[0], "center_out_minus": fit2[1],
        "profile_error_minus": fit2[3],
        "mass_outside_fit_windows_pct": 100*outside_mass/massf,
        "mass_drift_pct": 100*(massf-mass0)/mass0,
        "hamiltonian_drift_pct": 100*(hf-h0)/abs(h0)
    }

cases = []
for V0 in [0.0, 0.05, 0.1, 0.2]:
    for phase in [0.0, np.pi/2, np.pi]:
        cases.append((V0, phase))
for V0 in [0.4, 0.8, 1.2]:
    for phase in [0.0, np.pi]:
        cases.append((V0, phase))

results = pd.DataFrame([simulate(V0, phase) for V0, phase in cases])
results.to_csv("omega_field_v05_external_perturbation.csv", index=False)
print(results.to_string(index=False))

fig, ax = plt.subplots(figsize=(8, 4.8))
for phase, group in results.groupby("phase_rad"):
    ax.plot(group.V0, group.mass_outside_fit_windows_pct,
            marker="o", label=f"phase={phase:.3f} rad")
ax.set_xlabel("External potential amplitude V0")
ax.set_ylabel("Mass outside fitted soliton windows (%)")
ax.set_title("Structural response to localized external perturbation")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("omega_field_v05_perturbation_response.png", dpi=160)
plt.show()
