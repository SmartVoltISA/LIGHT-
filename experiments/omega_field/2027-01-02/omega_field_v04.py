"""
Ω-FIELD v0.4 — collision and structural identity of localized NLS solitons.

Model:
    i psi_t = -1/2 psi_xx - |psi|^2 psi

Method:
    Split-step Fourier, periodic domain [-80, 80), N=2048, dt=0.002.
    Two initially separated Galilean-boosted bright solitons collide.

Tests:
    equal and unequal amplitudes; relative phases 0, pi/2, pi.
    Post-collision sech-profile fitting tests whether each amplitude
    signature is retained. A convergence check repeats one case with
    smaller dt and finer spatial resolution.

Dependencies: numpy, pandas, scipy, matplotlib.
"""
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
import matplotlib.pyplot as plt

L, N, DT, T, SEPARATION, VELOCITY = 80.0, 2048, 0.002, 32.0, 18.0, 1.0
x = np.linspace(-L, L, N, endpoint=False)
dx = x[1] - x[0]
k = 2*np.pi*np.fft.fftfreq(N, d=dx)

def soliton(eta, center, velocity, phase):
    return eta/np.cosh(eta*(x-center))*np.exp(1j*(velocity*x+phase))

def hamiltonian(psi, spacing):
    derivative = (np.roll(psi, -1) - np.roll(psi, 1))/(2*spacing)
    density = np.abs(psi)**2
    return float(np.sum(0.5*np.abs(derivative)**2 - 0.5*density**2)*spacing)

def profile_fit(density, expected_center, radius=4.0):
    mask = np.abs(x-expected_center) < radius
    xx, yy = x[mask], density[mask]
    peak = xx[np.argmax(yy)]

    def residual(params):
        eta, center, scale = params
        z = np.clip(eta*(xx-center), -40, 40)
        return scale*(eta/np.cosh(z))**2 - yy

    fit = least_squares(
        residual, [0.7, peak, 1.0],
        bounds=([0.1, expected_center-radius, 0.5],
                [2.0, expected_center+radius, 1.5])
    )
    eta, center, scale = fit.x
    rel_error = np.sqrt(np.sum(residual(fit.x)**2) /
                        (np.sum(yy**2)+1e-30))
    return eta, center, scale, rel_error

def simulate(eta_left, eta_right, phase_difference,
             dt=DT, n=N, sample=False):
    xx = np.linspace(-L, L, n, endpoint=False)
    ddx = xx[1]-xx[0]
    kk = 2*np.pi*np.fft.fftfreq(n, d=ddx)
    psi = (eta_left/np.cosh(eta_left*(xx+SEPARATION/2))
           * np.exp(1j*VELOCITY*xx)
           + eta_right/np.cosh(eta_right*(xx-SEPARATION/2))
           * np.exp(1j*(-VELOCITY*xx+phase_difference)))
    initial_mass = float(np.sum(np.abs(psi)**2)*ddx)
    half_linear = np.exp(-0.5j*(kk**2/2)*dt)
    steps = int(round(T/dt))
    sample_times = [0, 6, 8, 9, 10, 12, 16, 24, 32]
    sample_steps = {int(round(t/dt)): t for t in sample_times}
    transient = []

    for step in range(steps+1):
        if sample and step in sample_steps:
            time = sample_steps[step]
            density = np.abs(psi)**2
            transient.append({
                "time": time,
                "max_density": float(density.max()),
                "total_mass": float(np.sum(density)*ddx),
                "mass_in_center_abs_x_lt_5": float(
                    np.sum(density[np.abs(xx)<5])*ddx)
            })
        if step == steps:
            break
        psi = np.fft.ifft(np.fft.fft(psi)*half_linear)
        psi *= np.exp(1j*np.abs(psi)**2*dt)
        psi = np.fft.ifft(np.fft.fft(psi)*half_linear)

    density = np.abs(psi)**2
    # Original left soliton travels right; original right soliton travels left.
    # Fit windows are ordered by their post-collision spatial positions.
    fits = []
    for expected in (-SEPARATION/2 + VELOCITY*T,
                     SEPARATION/2 - VELOCITY*T):
        mask = np.abs(xx-expected) < 4.0
        local_x, local_y = xx[mask], density[mask]
        peak = local_x[np.argmax(local_y)]

        def residual(params):
            eta, center, scale = params
            z = np.clip(eta*(local_x-center), -40, 40)
            return scale*(eta/np.cosh(z))**2-local_y

        fit = least_squares(
            residual, [0.7, peak, 1.0],
            bounds=([0.1, expected-4, 0.5],
                    [2.0, expected+4, 1.5])
        )
        eta, center, scale = fit.x
        err = np.sqrt(np.sum(residual(fit.x)**2) /
                      (np.sum(local_y**2)+1e-30))
        fits.append((eta, center, scale, err))

    final_mass = float(np.sum(density)*ddx)
    return initial_mass, final_mass, fits, transient, xx, density

cases = [
    ("equal_phi0", 0.70, 0.70, 0.0),
    ("equal_phi90", 0.70, 0.70, np.pi/2),
    ("equal_phi180", 0.70, 0.70, np.pi),
    ("unequal_phi0", 0.55, 0.80, 0.0),
    ("unequal_phi90", 0.55, 0.80, np.pi/2),
    ("unequal_phi180", 0.55, 0.80, np.pi),
]

identity_rows, transient_rows = [], []
for name, eta_left, eta_right, phase in cases:
    m0, mf, h0, hf, fits, transient, xx, density = simulate(
        eta_left, eta_right, phase, sample=True
    )
    drift = 100*(mf-m0)/m0
    for index, (eta_fit, center, scale, error) in enumerate(fits, start=1):
        identity_rows.append({
            "case": name, "post_collision_component": index,
            "input_eta_pair": f"{eta_left},{eta_right}",
            "relative_phase_rad": phase,
            "fitted_eta": eta_fit, "fitted_center": center,
            "amplitude_scale": scale,
            "relative_profile_error": error,
            "initial_mass": m0, "final_mass": mf,
            "mass_drift_percent": drift
        })
    for row in transient:
        transient_rows.append({"case": name, **row})

identity = pd.DataFrame(identity_rows)
transient = pd.DataFrame(transient_rows)
identity.to_csv("omega_field_v04_identity_results.csv", index=False)
transient.to_csv("omega_field_v04_collision_transients.csv", index=False)

# Numerical convergence check on the unequal-amplitude, zero-phase collision.
convergence_rows = []
for n, dt in [(2048, 0.002), (2048, 0.001), (4096, 0.001)]:
    m0, mf, h0, hf, fits, _, _, _ = simulate(0.55, 0.80, 0.0, dt=dt, n=n)
    for index, fit in enumerate(fits, start=1):
        convergence_rows.append({
            "N": n, "dt": dt, "component": index,
            "fitted_eta": fit[0], "fitted_center": fit[1],
            "amplitude_scale": fit[2],
            "relative_profile_error": fit[3],
            "mass_drift_percent": 100*(mf-m0)/m0
        })
pd.DataFrame(convergence_rows).to_csv(
    "omega_field_v04_convergence.csv", index=False
)

print("\nPost-collision fitted structures:")
print(identity.to_string(index=False))
print("\nConvergence:")
print(pd.DataFrame(convergence_rows).to_string(index=False))

# Plot maximum density during collision for equal-amplitude phase conditions.
fig, ax = plt.subplots(figsize=(8, 4.8))
for name in ["equal_phi0", "equal_phi90", "equal_phi180"]:
    part = transient[transient.case == name]
    ax.plot(part.time, part.max_density, marker="o", label=name)
ax.set_xlabel("Time")
ax.set_ylabel("Maximum field density")
ax.set_title("Collision transient versus relative phase")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("omega_field_v04_collision_phase.png", dpi=160)
plt.show()
