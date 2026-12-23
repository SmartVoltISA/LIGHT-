# OMEGA-LIGHT-STRUCTURE-STABILITY-003
**Date:** 2026-12-23  
**Status:** Numerical experiment completed; source, tests and results archived.

## Question
Does a noise-generated spatial pattern remain present after a local disturbance when the external disturbance is removed? Does it return to the same microscopic pattern?

## Model and protocol
- One-dimensional periodic discrete nonlinear Schrödinger equation (focusing DNLS).
- Strang split-step Fourier integration.
- Initial field: uniform amplitude 1 plus 1% independent complex Gaussian noise; no localized seed or continuing drive.
- Formation interval: 40 model time units; recovery interval: 40.
- Time step: 0.005.
- At the transition, apply a single phase-only kick of 1 radian to a contiguous 10% segment. No forcing is applied afterward.
- Nonlinear runs: gamma=0.25. Negative controls: gamma=0.
- Sizes: 128, 256, 512 sites; coupling: 0.5, 1, 2; three seeds per group (27 nonlinear and 27 linear runs).

## Measurements
Effective participation ratio PR=(sum |psi|^2)^2 / sum |psi|^4. PR near N indicates a broadly distributed state; lower PR indicates concentration. Also track normalized intensity-density correlation between kicked and unperturbed paired trajectories, and relative norm error.

## Results
| Sites | Coupling | Nonlinear formation PR | Nonlinear final kicked PR | Density correlation | Linear formation PR | Linear final kicked PR |
|---:|---:|---:|---:|---:|---:|---:|
| 128 | 0.5 | 41.37 | 30.88 | 0.772 | 127.97 | 118.06 |
| 128 | 1.0 | 35.65 | 30.79 | 0.403 | 127.98 | 116.35 |
| 128 | 2.0 | 62.83 | 57.90 | 0.175 | 127.98 | 115.27 |
| 256 | 0.5 | 76.90 | 67.34 | 0.774 | 255.95 | 247.68 |
| 256 | 1.0 | 71.78 | 53.84 | 0.663 | 255.95 | 240.11 |
| 256 | 2.0 | 108.51 | 89.37 | 0.591 | 255.95 | 236.49 |
| 512 | 0.5 | 153.13 | 130.62 | 0.911 | 511.90 | 503.02 |
| 512 | 1.0 | 154.42 | 101.21 | 0.746 | 511.90 | 497.94 |
| 512 | 2.0 | 205.42 | 165.00 | 0.659 | 511.90 | 494.71 |

Maximum relative norm error across nonlinear runs was below 2.2e-12. All groups retain substantially lower PR than their linear controls at the end of the unforced interval.

## Interpretation
**Supported within this model:** noise-generated concentration persists for the finite observation window after a one-off local phase perturbation, without continued external forcing.

**Not supported:** exact restoration of the original microscopic pattern. Density correlation varies considerably; for example it is low for N=128, coupling=2. The result is therefore better described as persistence of coarse concentration than return to the identical configuration.

## Limitations
1. DNLS focusing nonlinearity is explicitly assumed; this experiment does not derive it from first principles.
2. The system is finite, periodic, conservative and one-dimensional.
3. A 40-unit window does not establish asymptotic stability or an attractor.
4. A phase kick is a controlled perturbation, not a general disturbance class.
5. This is not evidence for self-organization of electromagnetic vacuum, photons, particles or physical space.

## Decision
Record a **positive finite-time persistence result** for this DNLS setup, with **partial perturbation robustness** and **no claim of microscopic recovery**. Next useful test: vary perturbation strength and type (phase kick, localized amplitude notch, and spatially distributed perturbation), while keeping matched negative controls and preregistered thresholds.

## Reproducibility
The Python source and unittest file are stored beside this report. The recorded experiment data are in the JSON result file. Local numerical checks were run during this session; GitHub Actions/CI was not run.
