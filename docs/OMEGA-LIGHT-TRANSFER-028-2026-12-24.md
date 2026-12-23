# OMEGA-LIGHT-TRANSFER-028
Date: 2026-12-24

## Question
Does the adaptive rewiring advantage transfer to unseen spatial templates and parameter values, rather than being tied to the training distribution?

## Protocol
- 2D periodic DNLS on an 8x8 grid: 64 nodes, 128 undirected edges, degree 4.
- RK4, dt=0.01.
- Training: 8 cases from four previously used spatial families, gamma=0.25, C=0.7 and 1.4.
- Held-out: 48 cases from four new spatial families, gamma=0.15 and 0.35, C=0.5 and 1.8, three seeds per combination.
- Adaptive search: 4 rounds × 5 candidate one-swap neighbours = 20 candidate evaluations.
- Random search: 20 independently generated graphs, each with four degree-preserving double-edge swaps.
- Both search methods select their final graph using the same training objective: minimum of the three horizon means + 0.25 × their average.
- Test horizons: 30, 100 and 200 integration steps.
- Metric: average of intensity-pattern absolute Pearson correlation and global-phase-invariant complex-state overlap.

## Held-out results
| Horizon | Adaptive mean | Adaptive minimum | Random-search selected mean | Random selected minimum | Mean of 20 random candidates |
|---:|---:|---:|---:|---:|---:|
| 30 | 0.98434 | 0.92112 | 0.97623 | 0.89595 | 0.97088 |
| 100 | 0.91957 | 0.74960 | 0.93337 | 0.83289 | 0.90901 |
| 200 | 0.84211 | 0.61386 | 0.81497 | 0.54108 | 0.81817 |

## Paired adaptive minus random-selected differences
| Horizon | Mean difference | Adaptive wins / 48 | Bootstrap 95% interval |
|---:|---:|---:|---:|
| 30 | +0.00812 | 36 | [+0.00439, +0.01228] |
| 100 | -0.01380 | 27 | [-0.02909, +0.00011] |
| 200 | +0.02715 | 30 | [+0.00949, +0.04483] |

## Interpretation
Transfer is partial and horizon-dependent. Adaptive search is better at 30 and 200 steps, but the random-search-selected graph is better at 100 steps. The 100-step paired bootstrap interval slightly overlaps zero. Both rewired graphs degrade relative to the original graph as the horizon grows. Therefore this experiment does not support a universal adaptive advantage; it supports a narrower claim that adaptive topology selection can improve some held-out regimes.

## Limitations
Only one DNLS model, one composite metric, four fixed unseen templates, 48 held-out cases, and finite candidate searches were tested. Candidate counts were matched (20 each), but search strategies differ: adaptive search takes sequential local moves; random search samples four swaps from the base graph. This is not a physical experiment and does not establish a law about light, vacuum, or space.

## Reproduction
Run `python experiments/transfer_generalization_028.py` with NumPy installed.
