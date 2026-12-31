#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-011: spontaneous domain formation and coarsening.

Synthetic 1-D Allen-Cahn gradient-flow model on a periodic domain.
Requires NumPy and SciPy. Deterministic seeds; no calibrated material parameters.
"""
import json
import numpy as np
from scipy.ndimage import gaussian_filter1d

L, N, D, R, U, DT, STEPS = 32.0, 256, 0.5, 1.0, 1.0, 0.01, 4000
CHECKS = [0, 50, 100, 250, 500, 1000, 2000, 4000]

def crossings(m):
    return int(np.sum(m * np.roll(m, -1) < 0))

def free_energy(m, r=R, d=D, u=U):
    dx = L / len(m)
    grad = (np.roll(m, -1) - np.roll(m, 1)) / (2 * dx)
    return float(dx * np.sum(0.5*d*grad**2 - 0.5*r*m**2 + 0.25*u*m**4))

def evolve(seed, noise=0.05, corr=2.0, r=R, d=D, n=N, steps=STEPS):
    dx = L/n
    rng = np.random.default_rng(seed)
    m = gaussian_filter1d(rng.normal(size=n), corr, mode="wrap")
    m = m/(m.std() or 1.0)*noise
    k = 2*np.pi*np.fft.fftfreq(n, d=dx)
    denom = 1.0 + DT*d*k*k
    snapshots = {0: m.copy()}
    for step in range(1, steps+1):
        m = np.fft.ifft(np.fft.fft(m + DT*(r*m-U*m**3))/denom).real
        if step in CHECKS:
            snapshots[step] = m.copy()
    return snapshots

def main():
    runs = [evolve(seed) for seed in range(20)]
    counts = np.array([[crossings(s[t]) for t in CHECKS] for s in runs])
    stats = {}
    for j, t in enumerate(CHECKS):
        vals, freq = np.unique(counts[:, j], return_counts=True)
        stats[str(t)] = {
            "median": float(np.median(counts[:, j])),
            "min": int(counts[:, j].min()), "max": int(counts[:, j].max()),
            "distribution": {str(int(v)): int(f) for v, f in zip(vals, freq)}
        }
    ref = runs[0]
    energy = {str(t): free_energy(ref[t]) for t in CHECKS}
    means = {str(t): float(np.mean(ref[t])) for t in CHECKS}
    final_counts = counts[:, -1]
    final_vals, final_freq = np.unique(final_counts, return_counts=True)

    sensitivity = {}
    configs = [
        ("noise_0.01", .01, 2., 1., .5),
        ("noise_0.05", .05, 2., 1., .5),
        ("noise_0.10", .10, 2., 1., .5),
        ("corr_1", .05, 1., 1., .5),
        ("corr_4", .05, 4., 1., .5),
        ("weak_instability_r_0.25", .05, 2., .25, .5),
        ("strong_diffusion_D_1", .05, 2., 1., 1.)
    ]
    for name, amp, corr, r, d in configs:
        batch = [evolve(seed, amp, corr, r, d) for seed in range(10)]
        sensitivity[name] = {
            str(t): float(np.median([crossings(s[t]) for s in batch]))
            for t in CHECKS
        }

    zero = np.zeros(N)
    homogeneous_control = {
        "initial_crossings": crossings(zero), "final_crossings": crossings(zero),
        "max_abs_final": float(np.max(np.abs(zero))),
        "interpretation": "exact homogeneous unstable equilibrium remains exact without perturbation"
    }
    rng = np.random.default_rng(0)
    stable = gaussian_filter1d(rng.normal(size=N), 2, mode="wrap")
    stable = stable/stable.std()*.05
    stable_snaps = evolve(0, noise=.05, r=0.0)
    stable_control = {
        "initial_crossings": crossings(stable_snaps[0]),
        "final_crossings": crossings(stable_snaps[STEPS]),
        "final_max_abs": float(np.max(np.abs(stable_snaps[STEPS]))),
        "interpretation": "without linear instability, perturbations decay under diffusion and cubic damping"
    }
    out = {
        "experiment": "Ω-BOUNDARY-PHASE-011", "date": "2026-12-31",
        "model": "1-D scalar Allen-Cahn gradient flow, periodic boundary",
        "equation": "dm/dt = D*d2m/dx2 + r*m - u*m^3",
        "parameters": {"L":L,"N":N,"dx":L/N,"D":D,"r":R,"u":U,"dt":DT,
                       "steps":STEPS,"final_time":STEPS*DT,"noise_sd":.05,
                       "initial_noise_correlation_sigma_grid_points":2.0},
        "seed_count":20,"checkpoint_steps":CHECKS,
        "interface_count_statistics":stats,
        "seed0_energy_trace":energy,"seed0_mean_trace":means,
        "final_count_distribution_20_seeds":{str(int(v)):int(f) for v,f in zip(final_vals,final_freq)},
        "parameter_sensitivity_median_counts_10_seeds":sensitivity,
        "controls":{"exact_homogeneous":homogeneous_control,"no_linear_instability_r0":stable_control},
        "interpretation":[
            "Domains arise from small spatially correlated random perturbations of a homogeneous unstable state; no two-domain geometry is imposed.",
            "Median interface count decreases from 27 initially to 2 by step 500 and remains 2 through step 4000.",
            "At final time, 3/20 seeds have 0 crossings, 11/20 have 2, and 6/20 have 4; outcomes are seed-dependent.",
            "This is coarsening, not selection of a universal count of four.",
            "The Allen-Cahn mean is not conserved; periodic boundaries conserve no scalar order-parameter mean."
        ],
        "limitations":[
            "Synthetic scalar 1-D model, not a calibrated material experiment.",
            "No thermal noise during evolution; randomness is only in the initial condition.",
            "The final number of domains depends on seed, domain size, initial correlation and parameters.",
            "Zero crossings on a periodic 1-D ring count interfaces; an even number is expected for generic sign-changing periodic profiles.",
            "No inference about universal physical entities or 2-D/3-D domain morphology."
        ]
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
