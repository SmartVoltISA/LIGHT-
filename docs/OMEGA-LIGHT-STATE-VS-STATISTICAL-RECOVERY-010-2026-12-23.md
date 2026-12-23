# Ω-LIGHT-010 — State recovery vs statistical-organization recovery
Date: 2026-12-23

## Question
After rewiring and restoring the original topology, does the system recover the exact spatial state, or only coarse statistical properties?

## Protocol
- 2D periodic 8×8 lattice; 64 nodes, 128 edges, degree 4.
- Focusing DNLS toy model: gamma=0.25, coupling=1, RK4 dt=0.01.
- Formation 500 steps; topology rewiring 300 steps; restore original edges and evolve 300 steps.
- 8 independent seeds; 0,1,2,4,8,16,32 degree-preserving edge swaps.
- Reference: same formed state evolved on intact topology for 600 steps.
- Metrics: spatial intensity correlation, 16-bin Jensen–Shannon histogram similarity (1=identical), participation ratio relative error, spatial autocorrelation similarity.

## Mean results
| Swaps | State correlation | Histogram similarity | PR relative error | Spatial autocorrelation similarity |
|---:|---:|---:|---:|---:|
| 0 | 1.0000 | 1.0000 | 0.0000 | 1.0000 |
| 1 | 0.8645 | 0.9226 | 0.0000 | 0.8283 |
| 2 | 0.7527 | 0.9343 | 0.0000 | 0.6740 |
| 4 | 0.5831 | 0.9258 | 0.0001 | 0.3613 |
| 8 | 0.1990 | 0.9100 | 0.0001 | 0.1933 |
| 16 | 0.1188 | 0.9142 | 0.0001 | 0.2241 |
| 32 | -0.0361 | 0.9133 | 0.0001 | 0.1739 |

## Interpretation
The exact spatial intensity pattern and spatial autocorrelation lose similarity as rewiring increases. The histogram remains similar and participation ratio changes by about 0.01% or less. This is consistent with preservation of coarse intensity statistics while the spatial arrangement changes.

Critical limitation: the initial condition is nearly uniform, and the resulting participation ratio is close to 64 (the maximum for 64 equally occupied nodes). Thus histogram and PR are weak discriminators here; their stability must not be overstated as robust structural recovery. This experiment does not establish a universal law or physical behavior of vacuum/light.

## Decision
Result is provisional. The next decisive test should use a nonuniform, reproducible patterned initial state (or a pattern-forming regime independently verified), then compare distribution, PR, spatial autocorrelation, and graph observables under identical rewiring. Add a stronger negative control and test sensitivity to timestep and duration before generalizing.

## Artifacts
- experiments/state_vs_statistical_recovery_010.py
- tests/test_state_vs_statistical_recovery_010.py
- experiments/state_vs_statistical_recovery_010_results.json
- docs/OMEGA-LIGHT-STATE-VS-STATISTICAL-RECOVERY-010-2026-12-23.md
