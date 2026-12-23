# OMEGA-LIGHT-STRUCTURAL-ROLE-005 — 2026-12-23

## Question
Does the location of an equal-strength perturbation within a noise-generated pattern change how much of the original intensity organization remains?

## Method
A 1D periodic focusing discrete nonlinear Schrödinger (DNLS) lattice was initialized with a uniform complex background plus 1% complex Gaussian noise. Parameters: N=128, nearest-neighbor coupling C=1, focusing coefficient gamma=0.25, Strang split-step Fourier integration, dt=0.01. The pattern evolved for 15 time units.

A single phase-only kick of 1 radian was then applied to exactly 10% of the sites, selected by one of four rules:
- peak: sites with highest intensity;
- trough: sites with lowest intensity;
- boundary: sites with largest centered local intensity gradient;
- random: uniformly selected sites.

After the intervention, no forcing was applied. The kicked and untouched copies evolved for another 15 time units. Eight independent seeds were used per target. The same protocol with gamma=0 served as a linear negative control. A timestep check used dt=0.02, 0.01, 0.005 and four seeds.

## Main result
Mean final correlation of normalized intensity distributions against the paired untouched trajectory:

| Target | Mean correlation | Sample SD |
|---|---:|---:|
| Boundary | 0.7640 | 0.0461 |
| Peak | 0.5732 | 0.1521 |
| Trough | 0.4033 | 0.1523 |
| Random | 0.3328 | 0.1444 |

Boundary-targeted kicks retained the strongest similarity to the unperturbed trajectory. Trough-targeted kicks had the weakest similarity among the three structure-defined classes. Random targeting was weakest overall.

Mean final participation ratios were 46.77 (boundary), 51.28 (peak), 43.19 (trough), and 53.24 (random), compared with 47.40 for the untouched paired trajectories. PR alone does not measure identity of the spatial pattern; correlation is the primary response metric here.

## Negative control
With gamma=0, mean final correlations were:
- peak: -0.1274
- trough: 0.1881
- boundary: 0.0877
- random: 0.0488

The nonlinear and linear controls therefore show different response patterns under the same intervention protocol. This does not by itself establish a universal mechanism.

## Numerical checks
Maximum post-kick relative norm drift across nonlinear runs was below 1.2e-13. The phase-only kick itself preserves site intensities and norm instantaneously. Timestep sensitivity was very small: for each target class, the four-seed mean final correlation changed by less than 0.0002 between dt=0.02 and dt=0.005.

## Interpretation and limits
Within this DNLS model, perturbation location matters. The gradient-defined boundary sites were less disruptive to the later intensity pattern than low-intensity sites or random sites. This suggests that spatial position relative to the existing pattern carries information about response sensitivity.

Important limitations:
1. This is a mathematical toy model, not an electromagnetic-vacuum experiment.
2. The focusing nonlinearity is explicitly built into the equation.
3. Correlation compares normalized intensity distributions, not phase-resolved complex states.
4. Only one kick magnitude, one affected fraction, one lattice size, and one main nonlinear parameter were used.
5. Selecting boundary sites by the largest discrete gradient is an operational definition, not a proof that these are physical interfaces.

## Decision
Record a positive, model-specific result: structural location predicts finite-time response to an equal phase perturbation in this setup. Next test should sweep perturbation strength and affected fraction, then vary gamma and lattice size. Avoid claiming universal node roles until the result survives those controls.
