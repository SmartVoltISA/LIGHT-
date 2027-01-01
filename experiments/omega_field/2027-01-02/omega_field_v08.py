import numpy as np
import pandas as pd
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import least_squares

# Ω-FIELD v0.8: local-component tracker for the 1D focusing cubic NLS.
L, N, dt, T = 80.0, 2048, 0.002, 24.0
dx = 2*L/N
x = np.linspace(-L, L-dx, N)
k = 2*np.pi*np.fft.fftfreq(N, d=dx)
kin_half = np.exp(-0.25j*k*k*dt)
sample_every = 20
sigma = 2.0

def soliton(eta, x0, velocity, phase=0.0):
    return eta/np.cosh(eta*(x-x0))*np.exp(1j*(velocity*(x-x0)+phase))

def detect_peaks(psi, previous_positions=None):
    rho = np.abs(psi)**2
    smooth = gaussian_filter1d(rho, sigma=2.0)
    peaks, _ = find_peaks(
        smooth,
        prominence=max(float(smooth.max())*0.015, 1e-7),
        distance=int(2.0/dx)
    )
    peaks = sorted(peaks, key=lambda p: smooth[p], reverse=True)
    if previous_positions:
        available = peaks.copy()
        selected = []
        # Greedy nearest-neighbour continuation; this is a provisional tracker,
        # not a proof of persistent identity through close encounters.
        for old_x in previous_positions:
            if not available:
                break
            q = min(available, key=lambda p: abs(x[p]-old_x))
            if abs(x[q]-old_x) < 12.0:
                selected.append(q)
                available.remove(q)
        for q in available:
            if len(selected) >= 3:
                break
            if all(abs(x[q]-x[p]) > 3.0 for p in selected):
                selected.append(q)
    else:
        selected = peaks[:3]
    return sorted(selected, key=lambda p: x[p])

def component_metrics(psi, peaks):
    rho = np.abs(psi)**2
    psi_x = np.fft.ifft(1j*k*np.fft.fft(psi))
    current = np.imag(np.conj(psi)*psi_x)
    bounds = [0] + [(peaks[i]+peaks[i+1])//2 for i in range(len(peaks)-1)] + [N]
    result = []
    for rank, peak in enumerate(peaks, start=1):
        lo, hi = bounds[rank-1], bounds[rank]
        local_rho = rho[lo:hi]
        local_x = x[lo:hi]
        mass = float(np.sum(local_rho)*dx)
        centroid = float(np.sum(local_x*local_rho)*dx/mass) if mass > 1e-12 else np.nan
        momentum = float(np.sum(current[lo:hi])*dx)
        variance = float(np.sum((local_x-centroid)**2*local_rho)*dx/mass) if mass > 1e-12 else np.nan
        width = float(np.sqrt(max(variance, 0.0))) if np.isfinite(variance) else np.nan
        yy = np.sqrt(local_rho)
        if len(local_x) > 5 and np.max(yy) > 0:
            def residual(par):
                amp, eta, center = par
                return amp/np.cosh(np.clip(eta*(local_x-center), -40, 40))-yy
            fit = least_squares(
                residual,
                [float(np.sqrt(rho[peak])), 0.55, float(x[peak])],
                bounds=([0, 0.05, float(local_x[0])-2],
                        [3, 2, float(local_x[-1])+2]),
                max_nfev=60
            )
            eta_fit = float(fit.x[1])
            profile_error = float(np.linalg.norm(fit.fun)/(np.linalg.norm(yy)+1e-15))
        else:
            eta_fit, profile_error = np.nan, np.nan
        result.append({
            "component_rank_by_position": rank,
            "peak_x": float(x[peak]),
            "mass_voronoi_basin": mass,
            "centroid": centroid,
            "momentum_voronoi_basin": momentum,
            "width_rms": width,
            "phase_at_peak": float(np.angle(psi[peak])),
            "eta_sech_fit": eta_fit,
            "sech_relative_error": profile_error
        })
    return result

def run_case(V0, kind, phase=0.0):
    potential = V0*np.exp(-(x/sigma)**2)
    if kind == "single":
        psi = soliton(0.55, -9.0, 1.0)
    else:
        psi = (soliton(0.55, -9.0, 1.0) +
               soliton(0.8, 9.0, -1.0, phase))
    initial_mass = float(np.sum(np.abs(psi)**2)*dx)
    previous_positions = None
    rows = []
    for step in range(int(round(T/dt))+1):
        if step % sample_every == 0:
            peaks = detect_peaks(psi, previous_positions)
            previous_positions = [float(x[p]) for p in peaks]
            metrics = component_metrics(psi, peaks)
            total_mass = float(np.sum(np.abs(psi)**2)*dx)
            for item in metrics:
                rows.append({
                    "V0": V0, "kind": kind,
                    "initial_phase": phase if kind == "pair" else 0.0,
                    "t": step*dt,
                    "detected_component_count": len(peaks),
                    "total_mass": total_mass,
                    **item
                })
        if step == int(round(T/dt)):
            break
        # Correct Strang split: half kinetic, full potential/nonlinear,
        # half kinetic. Kinetic generator is -1/2 d_xx.
        psi = np.fft.ifft(np.fft.fft(psi)*kin_half)
        psi *= np.exp(-1j*(potential-np.abs(psi)**2)*dt)
        psi = np.fft.ifft(np.fft.fft(psi)*kin_half)
    final_mass = float(np.sum(np.abs(psi)**2)*dx)
    return rows, 100*(final_mass-initial_mass)/initial_mass

def main():
    all_rows, summary = [], []
    for V0 in (0.2, 0.8):
        for kind, phase in (("single", 0.0), ("pair", 0.0), ("pair", np.pi)):
            rows, drift = run_case(V0, kind, phase)
            all_rows.extend(rows)
            frame = pd.DataFrame(rows)
            summary.append({
                "V0": V0, "kind": kind,
                "initial_phase": phase if kind == "pair" else 0.0,
                "frames": int(frame.t.nunique()),
                "component_rows": len(frame),
                "min_detected_components": int(frame.detected_component_count.min()),
                "max_detected_components": int(frame.detected_component_count.max()),
                "mass_drift_pct": drift,
                "max_sech_relative_error": float(frame.sech_relative_error.max())
            })
    pd.DataFrame(all_rows).to_csv("omega_field_v08_component_tracks.csv", index=False)
    pd.DataFrame(summary).to_csv("omega_field_v08_summary.csv", index=False)

if __name__ == "__main__":
    main()
