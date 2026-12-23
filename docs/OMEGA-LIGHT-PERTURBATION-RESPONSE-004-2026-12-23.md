# OMEGA-LIGHT-PERTURBATION-RESPONSE-004
Date: 2026-12-23

## Question
After a pattern forms from weak distributed noise in a focusing DNLS lattice, how does it respond to distinct one-time perturbations when external forcing is then removed?

## Method
1D periodic lattice, N=128, nearest-neighbour coupling C=1, focusing coefficient gamma=0.25, uniform unit background plus 1% complex Gaussian noise. Strang split-step Fourier integrator, dt=0.01. Pattern formation interval 15 model-time units; then one instantaneous intervention and 15 further units of unforced evolution. Four independent seeds per condition. Paired unperturbed trajectory serves as reference. Linear gamma=0 controls were run for local phase, local amplitude, and distributed-noise interventions.

Interventions: local phase shift 0.25, 1, or 2 radians on 10% of sites; local amplitude multiplier 0.5 or 0.1 on 10%; distributed complex noise amplitude 0.01 or 0.1; global phase shift 1 radian. Density-pattern similarity is Pearson correlation between normalized site intensities. PR is effective participation ratio; lower values mean stronger concentration.

## Results
Across nonlinear runs, mean formation PR was 125.91 and mean unperturbed reference final PR was 48.18. Final density correlations against the paired unperturbed trajectory:
- Local phase 0.25 rad: 0.877
- Local phase 1 rad: 0.864
- Local phase 2 rad: 0.770
- Local amplitude x0.5: 0.892
- Local amplitude x0.1: 0.806
- Distributed noise 0.01: 0.981
- Distributed noise 0.1: 0.603
- Global phase 1 rad: 1.000

The linear controls do not form a comparable pattern (formation PR about 127.98). Their final correlations were 0.061 for local phase, 0.063 for local amplitude, and 0.176 for distributed noise. This contrast is consistent with a nonlinear pattern-forming regime, but it is not proof of a universal resilience law.

Maximum norm drift measured from immediately after the intervention was 8.54e-14. This correctly excludes intentional norm changes caused by amplitude/noise interventions.

## Interpretation
Supported: in this selected DNLS regime, noise-generated density structure forms and several perturbations leave substantial pattern similarity after unforced evolution. A global phase shift leaves density exactly invariant, as expected because it changes phase but not intensity.

Not established: exact return to the original microscopic state, universal stability across parameters, autonomous structure formation in physical vacuum, or physical self-organization of light. The nonlinear equation already contains the focusing mechanism.

## Next falsification step
Sweep perturbation strength continuously, include perturbations targeted at the highest-density sites versus low-density sites, increase seed count, and test longer post-intervention times. Compare density correlation, PR, and phase-sensitive overlap. A robust result should survive these changes and distinguish genuine recovery from mere persistence or dephasing.
