# OMEGA-LIGHT-ROBUST-023
Date: 2026-12-24

## Question
Can a degree-preserving alternative topology be found that remains similar across multiple spatial states and perturbation families?

## Model
2D periodic DNLS, 8×8 nodes, 128 undirected edges, degree 4, γ=0.25, RK4 dt=0.01. The score averages intensity-pattern correlation and global-phase-invariant complex-state overlap at multiple snapshots.

## Search
Four spatial templates × four perturbations × two training seeds × two coupling values (0.7, 1.4) = 64 training cases. Search 72 alternatives: 24 each with 1, 2, and 4 degree-preserving double-edge swaps. The selected candidate used one swap: remove (0,5) and (7,61); add (0,7) and (5,61). It preserves 128 edges and degree 4 at all nodes.

## Held-out validation
Four templates × four perturbations × two unseen seeds × two coupling values = 64 cases. At snapshots 20, 40, 60, selected mean score = 0.998687; mean of per-case random-control medians = 0.995581. The selected graph beat random-control medians in 52/64 cases; paired Wilcoxon p = 1.47e-5.

## Longer horizon
At snapshots 40, 80, 120, selected mean = 0.995602 versus random-control median mean = 0.986806. Selected graph won in 53/64 cases; paired Wilcoxon p = 4.32e-8.

## Subgroup qualification
The selected topology was not best in every subgroup. For the mixed-asymmetric spatial template, shorter-horizon selected mean = 0.996718 versus random = 0.998193; longer-horizon selected = 0.989287 versus random = 0.990764. Therefore this is aggregate improvement, not universal superiority.

## Interpretation
A multi-condition search found a one-swap alternative that generalized to held-out seeds and outperformed random rewiring on average, including at longer horizons. This supports conditional functional substitutability in this DNLS model and tested state family. It does not establish universal equivalence, unique optimality, or physical claims about vacuum/nature.

## Limitations
Finite candidate pool; one model; held-out seeds but same spatial/perturbation families; finite random controls; composite similarity metric rather than complete causal/mechanistic equivalence.

## Decision
Keep this as a candidate robust topology, not a proven universal equivalent. Next preregister a worst-case acceptance threshold, expand spatial and perturbation families, and validate on entirely new families and parameter ranges.
