# Ω-LIGHT-006 — Structural Perturbation Threshold
Date: 2026-12-23

## Question
Does structural location and affected fraction determine the resilience of a noise-generated pattern?

## Protocol
1D periodic focusing DNLS, N=128, C=1, gamma=0.25, Strang split-step Fourier, dt=0.02. Near-uniform unit background plus 1% complex Gaussian noise; formation interval 8, then a phase-only kick and free evolution for 8. Correlation compares normalized intensity profiles of kicked and unperturbed trajectories.

Four target classes: peaks, troughs, maximum local intensity-gradient sites (boundary proxy), and random sites. Affected fractions: 1, 5, 10, 20, 40%; phase kicks: 0.25, 1, 2 radians; four seeds per cell: 240 nonlinear runs. Linear gamma=0 controls: four targets, three fractions (5,20,40%), four seeds: 48 controls.

## Main findings
Mean correlation across the three kick strengths:
- Peaks: 1%=0.687, 5%=0.520, 10%=0.535, 20%=0.570, 40%=0.566.
- Troughs: 1%=0.674, 5%=0.066, 10%=-0.272, 20%=-0.420, 40%=-0.467.
- Boundaries: 1%=0.662, 5%=0.507, 10%=0.360, 20%=0.272, 40%=0.211.
- Random: 1%=0.713, 5%=0.424, 10%=0.356, 20%=0.355, 40%=0.017.

Linear controls at 5/20/40% and 1 rad remain low (roughly -0.12 to 0.22), and do not reproduce the nonlinear pattern regime.

## Interpretation
The strongest dependence on affected fraction occurs for trough-targeted kicks. Boundary-targeted response degrades progressively. Peak-targeted response is comparatively flat in this parameter scan. This supports non-uniform perturbation sensitivity within this specific DNLS pattern.

## Caveats
Correlation below 0.5 is only an operational diagnostic, not a physical critical threshold. Negative correlation means the normalized intensity profiles are anticorrelated, not that the field energy is negative. Results are from one lattice size and one nonlinear coefficient; only four seeds per condition. Correlation is not full complex-state fidelity. No physical-vacuum inference is justified. GitHub CI was not run.
