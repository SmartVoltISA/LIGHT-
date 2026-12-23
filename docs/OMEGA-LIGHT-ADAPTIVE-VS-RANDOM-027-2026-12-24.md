# OMEGA-LIGHT-ADAPTIVE-VS-RANDOM-027
Date: 2026-12-24

## Question
Does selecting degree-preserving rewiring moves using training dynamics preserve the original dynamics better than random rewiring, including at longer horizons?

## Protocol
- 2D periodic DNLS, 8×8 grid, 64 nodes, 128 undirected edges, degree 4.
- gamma=0.25, dt=0.01, RK4.
- Four heterogeneous spatial templates; coupling C=0.7 and 1.4.
- Training: 8 cases (one seed per template/coupling).
- Held-out: 16 cases (two different seeds per template/coupling).
- Three accepted double-edge swaps. Each swap preserves node degrees and edge count.
- Adaptive search: five random candidate swaps evaluated at each round; choose candidate maximizing min(mean score across horizons)+0.25×average horizon mean.
- Random control: 12 independently generated graphs, each with three degree-preserving swaps.
- Metric at steps 30, 75, 150: mean of intensity-pattern absolute Pearson correlation and global-phase-invariant complex-state overlap.

## Held-out results
| Horizon | Adaptive mean | Adaptive minimum | Random mean (12 graphs) | Random SD | Worst scenario across random graphs |
|---:|---:|---:|---:|---:|---:|
| 30 | 0.99912 | 0.99585 | 0.99251 | 0.00287 | 0.94046 |
| 75 | 0.99203 | 0.97151 | 0.95612 | 0.01156 | 0.80372 |
| 150 | 0.95407 | 0.85464 | 0.89006 | 0.01655 | 0.66307 |

The adaptive graph preserved degree 4 at all 64 nodes and remained connected.

## Interpretation
In this finite test, the selected adaptive topology outperformed the average random rewired topology at every tested horizon. The gap increased at longer horizons. This is evidence that placement of links, and the selection rule, can matter beyond edge count and degree sequence.

## Important limitations
The comparison is not compute-budget matched: adaptive selection evaluates five candidates per round over three rounds, while the random control evaluates 12 final graphs. Training has only eight cases and held-out testing 16 cases across four fixed templates. The adaptive result is one selected graph from one search. This is a DNLS toy model, not evidence about physical vacuum or light. No CI or external validation is claimed.

## Reproduction
Run `python experiments/adaptive_vs_random_027.py` with NumPy and SciPy installed.
