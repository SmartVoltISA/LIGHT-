# Ω-LIGHT-013 — Adaptive topology rewiring
Date: 2026-12-23

## Question
Can a graph adapt its connections from the current local state and preserve or recover organization better than random rewiring?

## Protocol
- 2D periodic 8×8 lattice: 64 nodes, 128 undirected edges, degree 4.
- DNLS toy dynamics: dz/dt = i(C A z + γ|z|²z), C=1, γ=0.25, RK4 dt=0.01.
- Initial field: two separated smooth Gaussian amplitude peaks, weak random phase and complex noise.
- Formation on fixed graph: 300 steps.
- Six rounds of 50 dynamical steps. Dynamic conditions receive exactly four degree-preserving double-edge swaps per round (24 total).
- Conditions: fixed topology; random valid swaps; adaptive swaps minimizing the sum of endpoint intensity differences on new edges; anti-adaptive swaps maximizing that quantity.
- Eight seeds. Same edge count and degree sequence in all conditions.

## Results (means over 8 seeds)
| Condition | Correlation with fixed reference | Mean edge intensity difference | Swaps |
|---|---:|---:|---:|
| Fixed | 1.0000 | 0.1480 | 0 |
| Random | 0.4197 | 0.1641 | 24 |
| Adaptive | 0.2764 | 0.1625 | 24 |
| Anti-adaptive | 0.3725 | 0.1686 | 24 |

Maximum relative norm drift from formed state across runs: 1.67e-8.

## Interpretation
The tested local adaptation rule did not outperform random rewiring on the primary metric (similarity to the fixed-topology reference). It did produce a smaller final mean intensity difference along edges than the anti-adaptive control, which is consistent with the rule's local objective, but this did not translate into better preservation of the global state. The adaptive condition was slightly worse than random on the primary correlation metric.

This is a negative result for this specific adaptation rule and parameterization. It does not show that adaptive topology cannot self-organize; it shows that the chosen local rule, update cadence, and DNLS regime did not demonstrate that capability.

## Limitations
- One graph family, one nonlinear parameter set, one family of initial profiles.
- Eight seeds and a short finite horizon.
- Adaptive objective uses instantaneous intensity only; it ignores phase, temporal correlation, edge utility and global connectivity.
- The fixed reference is a counterfactual trajectory, not a universal optimum.
- No claim about physical vacuum, photons or real-space dynamics.

## Decision
Do not promote this adaptation rule as a successful self-organization mechanism. Next experiment should compare local rules that use temporal co-fluctuation or phase-sensitive coupling, with preregistered objective and an independent held-out set of seeds.
