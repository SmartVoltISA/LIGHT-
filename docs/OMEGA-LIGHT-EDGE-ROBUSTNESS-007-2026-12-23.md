# OMEGA-LIGHT-EDGE-ROBUSTNESS-007 — 2026-12-23

## Question
Does edge placement affect the response of a noise-formed pattern when links are temporarily removed and then restored?

## Protocol
A 64-site periodic focusing DNLS lattice starts from a uniform complex background plus 1% distributed complex noise. It evolves for 8 time units. Selected nearest-neighbour edges are deleted for 4 time units, then all original edges are restored for 4 time units. The comparison trajectory evolves without edge deletion. Four seeds are used for each of four intervention classes and four nominal fractions.

Intervention classes: random edges; edges incident to low-intensity nodes; edges incident to high-intensity nodes; edges with largest local intensity gradient. Fractions: 2%, 8%, 16%, 25%. RK4 time step: 0.01.

## Mean recovered density correlation
| Intervention | 2% | 8% | 16% | 25% |
|---|---:|---:|---:|---:|
| Random edges | 0.015 | -0.027 | -0.103 | 0.013 |
| Edges incident to trough nodes | 0.510 | 0.543 | 0.394 | 0.319 |
| Edges incident to peak nodes | -0.210 | -0.435 | -0.369 | -0.308 |
| Boundary edges | 0.327 | 0.123 | 0.121 | 0.119 |

Maximum relative norm drift after the intervention was below 5.2e-9.

## Interpretation
Edge placement matters in this graph model. Trough-incident edge deletion preserved more similarity to the reference than peak-incident deletion. Boundary-edge removal caused a notable loss of similarity. The results are finite-time and do not demonstrate universal functional roles.

Important caveat: node-based interventions remove incident edges and therefore do not always remove the same exact number of edges as edge-based interventions. Restoring topology does not restore the phase state that evolved while links were absent.

## Limitations
One-dimensional periodic nearest-neighbour graph; focusing nonlinearity is built in; four seeds per condition; no asymptotic stability or physical-vacuum claim.

## Next test
Compare bridge edges and non-bridge edges at exactly matched edge counts and matched degree changes. Then compare exact restoration with rewiring replacement edges.
