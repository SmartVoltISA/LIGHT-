# OMEGA-LIGHT-TEMPORAL-EDGE-INFLUENCE-031
Date: 2026-12-24

## Question
Does an edge have stable importance, or does its measured influence depend on when it is perturbed?

## Method
2D periodic DNLS 8×8, 64 nodes, 128 undirected edges, RK4, dt=0.01. For each probe edge, remove it temporarily for a 30-step interval, restore it, and compare the perturbed trajectory with the intact reference at step 200. Damage is 1 minus the mean of intensity-pattern correlation and global-phase-invariant state overlap.

Windows: early (steps 1–30), middle (71–100), late (171–200). 24 evenly sampled edges from the 128-edge lattice were probed. Training used 8 cases with gamma=.25 and C=.7/1.4. Transfer tests used 12 cases built from four new spatial templates, gamma=.15/.35 and C=.5/1.8.

## Rank-transfer results
Spearman correlation between edge rankings on training and test cases:

| Training window → test window | Early | Middle | Late |
|---|---:|---:|---:|
| Early | 0.283 | 0.011 | 0.040 |
| Middle | 0.021 | 0.222 | -0.425 |
| Late | -0.185 | 0.256 | 0.093 |

Training edge rankings across windows:

| Window pair | Spearman rho |
|---|---:|
| Early vs middle | 0.207 |
| Early vs late | -0.321 |
| Middle vs late | -0.263 |

## Interpretation
Measured edge influence is time-window dependent in this model. Transfer of edge rankings from training to new regimes is weak, and some cross-window comparisons are negative. This argues against assigning a single context-free importance score to each edge.

## Limitations
Only 24 of 128 edges were sampled. Training has 8 cases; test has 12. Perturbation lasts 30 steps and is then removed; the endpoint is step 200. Results are exploratory and specific to this DNLS toy model. They do not establish a physical law about light or vacuum.

## Reproduction
Run `python experiments/temporal_edge_influence_031.py` with NumPy and SciPy.
