# OMEGA-LIGHT-026 — Rewiring versus adaptive rewiring
Date: 2026-12-24

## Question
Does changing edge placement while preserving edge count and node degrees retain the tested DNLS dynamics better than random rewiring, and can a training-guided adaptive rule improve the result?

## Model and protocol
- 8×8 periodic graph, 64 nodes, 128 undirected edges.
- DNLS: gamma=0.25, dt=0.01, RK4; couplings 0.7 and 1.4.
- Two spatial templates (IDs 0 and 2); two training seeds and two disjoint held-out seeds for each template/coupling: 8 training and 8 held-out cases.
- Double-edge swaps preserve edge count and every node degree.
- Random condition: three independently generated rewired graphs per swap count.
- Adaptive condition: at each step, sample three valid swaps and retain the one with highest mean training score.
- Swap counts: 1, 2, 4, 8.
- Score is the mean of intensity-pattern Pearson correlation and global-phase-invariant complex-state overlap at steps 10, 20, 30.

## Results

Baseline held-out score: mean 1.00000, minimum 1.00000.

| Swaps | Random mean range | Random minimum range | Adaptive mean | Adaptive minimum |
|---:|---:|---:|---:|---:|
| 1 | 0.99742–0.99999 | 0.99241–0.99998 | 0.99964 | 0.99867 |
| 2 | 0.99683–0.99947 | 0.98854–0.99786 | 0.99920 | 0.99815 |
| 4 | 0.99406–0.99706 | 0.98547–0.99341 | 0.99671 | 0.99367 |
| 8 | 0.98773–0.99214 | 0.96872–0.98286 | 0.99508 | 0.98807 |

## Interpretation
In this pilot, the adaptive rule produced a higher held-out mean and minimum than the three sampled random rewires at eight swaps. This is a promising signal, not a statistically established advantage. The adaptive search had only three candidate swaps per step and the held-out set contained eight cases.

Degree-preserving rewiring keeps edge count and node degrees fixed but changes geometric placement. Similarity on this short horizon does not imply equivalence at longer horizons or across other initial fields.

## Next check
Increase independent seeds and templates, expand the random-rewire control distribution, test longer horizons, and compare adaptive selection against a random search with the same candidate-evaluation budget.

## Reproducibility
Run `python experiments/rewiring_vs_adaptation_026.py` with NumPy and SciPy installed. Values in the results file are from an executed Python run of this protocol. No CI run is claimed.
