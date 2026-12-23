# OMEGA-LIGHT-MULTIHORIZON-ADAPTATION-029
Date: 2026-12-24

## Question
Does selecting topology using several time horizons at once improve transfer compared with single-horizon selection?

## Protocol
- 2D periodic DNLS on 8×8 grid: 64 nodes, 128 undirected edges, degree-preserving swaps.
- RK4, dt=0.01; evaluate steps 30, 100, 200.
- Training: 8 cases from four earlier spatial templates at gamma=0.25 and coupling C=0.7 or 1.4.
- Held-out: 48 cases from four different spatial templates, gamma in {0.15,0.35}, C in {0.5,1.8}, three seeds per combination.
- Generate 20 candidates, each with four double-edge swaps. All candidate-selection strategies use the same pool and exactly 20 candidate evaluations.
- Short strategy maximizes training mean at step 30; long strategy maximizes training mean at step 200; multi strategy maximizes min(mean across horizons)+0.25×mean of horizon means.

## Results
All three training selection rules selected candidate 10. On held-out data:
| Horizon | Selected candidate mean | Minimum case | Mean of 20-candidate pool | Pool best |
|---:|---:|---:|---:|---:|
| 30 | 0.97603 | 0.83378 | 0.97102 | 0.98579 |
| 100 | 0.93225 | 0.86012 | 0.90898 | 0.94978 |
| 200 | 0.81218 | 0.49267 | 0.81507 | 0.87692 |

The unselected candidate 0 scored 0.96515, 0.89553, and 0.76736 at the three horizons respectively. The selected candidate preserved degree 4 and connectivity.

## Interpretation
Multi-horizon selection did not produce a distinct topology in this run: short-, long-, and multi-horizon objectives all selected the same candidate. That candidate transferred better than an unselected random candidate and exceeded the pool mean at horizons 30 and 100, but slightly underperformed the pool mean at 200. Its worst held-out case at 200 steps was weak (0.49267). Therefore, mean-based multi-horizon selection did not guarantee robust long-horizon behavior.

## Limitations
Only 20 candidates from one random pool, 8 training cases and 48 held-out cases. Four new spatial templates and two values each of gamma and coupling were tested. The same candidate won all three mean-based objectives, so this run cannot establish a distinct advantage of multi-horizon optimization. This is a DNLS toy model, not a physical claim about light or vacuum. No CI run is claimed.

## Reproduction
Run `python experiments/multihorizon_adaptation_029.py` with NumPy installed.
