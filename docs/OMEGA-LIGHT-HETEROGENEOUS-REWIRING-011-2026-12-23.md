# Ω-LIGHT-011 — Heterogeneous-field topology rewiring
Date: 2026-12-23

## Question
Does the apparent preservation of coarse statistics under topology rewiring persist when the initial field is spatially heterogeneous?

## Model and protocol
- 2D periodic 8×8 lattice, 64 nodes, 128 undirected edges, degree 4.
- Focusing DNLS toy model: dz/dt = i(C A z + γ |z|² z), C=1, γ=0.25.
- RK4, dt=0.01.
- Initial condition: two separated smooth Gaussian amplitude peaks, weak random phase and small complex noise.
- Form on original graph for 500 steps; rewire for 300; restore original graph and evolve for 300.
- Rewiring levels: 0, 1, 2, 4, 8, 16, 32 accepted double-edge swaps.
- Eight independent seeds. Every swap preserves edge count and exact node degree sequence.
- Reference: same formed state evolved for 600 steps on the intact graph.

## Mean results (8 seeds)
| Swaps | State-density correlation | Histogram similarity | Spatial autocorrelation similarity | PR relative error |
|---:|---:|---:|---:|---:|
| 0 | 1.0000 | 1.0000 | 1.0000 | 0.0000 |
| 1 | 0.8766 | 0.8792 | 0.8824 | 0.0262 |
| 2 | 0.7708 | 0.8824 | 0.7846 | 0.0465 |
| 4 | 0.6576 | 0.8263 | 0.7169 | 0.0978 |
| 8 | 0.4402 | 0.8448 | 0.5909 | 0.0959 |
| 16 | 0.4207 | 0.8433 | 0.6369 | 0.1279 |
| 32 | 0.0170 | 0.8629 | 0.2477 | 0.1239 |

PR reference mean = 56.07. Maximum reported relative norm drift during recovery is about 1.82e-8.

## Interpretation
The heterogeneous initial condition makes the test more discriminating. As rewiring increases, the exact density configuration loses similarity, and spatial autocorrelation also declines. Histogram similarity remains comparatively high (about 0.83–0.88), but is not evidence that the spatial organization survived: it only says the one-point intensity distribution remains similar. PR changes by roughly 2.6–12.8% across nonzero rewiring levels, so even this coarse concentration measure is not invariant.

The trend is not strictly monotonic at every intermediate level; individual seeds differ. At 32 swaps, mean state correlation is near zero while histogram similarity remains 0.863. This supports a limited distinction between pointwise state identity and coarse intensity statistics in this model.

## Limitations
- A single 2D periodic graph family and one DNLS parameter set.
- Eight seeds, finite evolution windows, and one prescribed heterogeneous initial profile.
- Histogram similarity uses a Jensen–Shannon-derived score with a shared range and fixed 20 bins; it discards spatial arrangement.
- Spatial autocorrelation is a finite-grid descriptor, not a universal measure of structure.
- Norm conservation is a numerical consistency check, not validation of physical realism.
- This is a toy-model result, not evidence about vacuum, photons, or physical spacetime.

## Decision
The previous uniform-field result was not solely an artefact of uniform initial data: coarse intensity histograms remain more similar than the spatial state. However, the heterogeneous test shows meaningful changes in PR and spatial correlations. Do not claim recovery of organization. Next, test multiple heterogeneous profiles and compare against phase-randomized and spatially shuffled controls, with preregistered metrics.
