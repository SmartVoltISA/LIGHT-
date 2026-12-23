# OMEGA-LIGHT-ROBUST-MINIMUM-025
Date: 2026-12-24

## Question
Can the 8x8 periodic DNLS graph be sparsified while retaining robust dynamical similarity, not merely a high average score?

## Protocol
- 64 nodes, 128 undirected periodic nearest-neighbour edges.
- DNLS: gamma=0.25, dt=0.01, RK4; coupling C in {0.7, 1.4}.
- Four fixed heterogeneous spatial templates.
- 32 training cases (4 templates × 2 couplings × 4 seeds); rank each edge by single-edge ablation damage on training cases.
- 32 held-out cases (same four templates and couplings, disjoint seeds).
- Candidate removals k={2,4,6,8,10,12}, drawn from the 32 least influential edges; one cumulative candidate plus random subsets per k.
- Reject disconnected graphs and graphs with minimum degree below 2.
- Score averages, at steps 20, 40, 60, intensity-pattern Pearson correlation and global-phase-invariant complex-state overlap.

## Results
58 candidates passed the graph-structure filter. Best candidate at each deletion count, selected by maximum worst-case held-out score:

| Removed | Candidates | Mean | Minimum | 10th percentile | Min degree |
|---:|---:|---:|---:|---:|---:|
| 2 | 13 | 0.98457 | 0.89773 | 0.91383 | 3 |
| 4 | 12 | 0.97750 | 0.86475 | 0.88464 | 2 |
| 6 | 12 | 0.97345 | 0.83869 | 0.86694 | 3 |
| 8 | 9 | 0.96808 | 0.82882 | 0.84986 | 2 |
| 10 | 5 | 0.96659 | 0.81430 | 0.85318 | 2 |
| 12 | 7 | 0.96060 | 0.79650 | 0.82915 | 2 |

## Decision
Predeclared robustness screen: connected, minimum degree >=2, mean score >=0.95, and 10th percentile >=0.90. No candidate met every condition: even the best 2-edge candidate had a worst-case score of 0.89773. Two-edge pruning is the strongest candidate in this finite search, not a proven minimum.

## Interpretation and limits
The average score stays high as edges are removed, but the lower tail deteriorates. This supports treating worst-case and lower-quantile performance as essential constraints. It does not establish physical equivalence, a universal minimum graph, or a theorem about space/light. The held-out set changes seeds but reuses the same four spatial templates. Search was finite and restricted to the 32 lowest single-edge ablation scores; interactions between simultaneous deletions may change rankings.

## Reproducibility
Run `python experiments/robust_minimum_025.py` with NumPy installed. The script recomputes edge ranking, candidate generation, held-out scores, and summary. No CI run is claimed.
