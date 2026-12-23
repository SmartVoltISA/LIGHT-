# OMEGA-LIGHT-MINIMAL-STRUCTURE-024
Date: 2026-12-24

## Question
How much can the graph be sparsified while preserving the tested dynamics, and are there multiple distinct sparse alternatives?

## Model and metric
2D periodic DNLS, 8×8 nodes, 128 base edges, γ=0.25, RK4 dt=0.01. Score averages intensity-pattern correlation and global-phase-invariant complex-state overlap at steps 20, 40, 60.

## Random pruning baseline
48 cases per deletion level (4 spatial templates × 2 couplings × 6 seeds). Mean score declined from 1.000 at 0 deletions to 0.98105 (2), 0.96980 (4), 0.94934 (8), 0.93541 (12), 0.92543 (16), 0.91047 (24), and 0.89543 (32).

## Ranked pruning
Each edge's ablation cost was measured on 32 training cases (4 templates × 2 couplings × 4 seeds). Edges were ranked from least to most influential. Held-out validation used 32 cases (new seeds) and 30 random-pruning controls per case.

At 8 removed edges (120 remaining), ranked pruning mean score = 0.966793, minimum = 0.808153, versus mean per-case random-control medians = 0.952237. It beat the random median in 31/32 held-out cases (paired Wilcoxon p=4.66e-9). Graph remained connected, minimum degree 1.

At 16 removed (112 remaining), mean = 0.951104; graph remained connected with minimum degree 1. At 24 removed (104 remaining), mean = 0.937790, but graph disconnected into two components and included an isolated node. At 32 removed, it had three components and two isolated nodes.

## Multiple alternatives
40 distinct 8-edge removals were sampled from the 24 least influential edges. Several connected alternatives produced similar aggregate scores; best five means ranged from 0.96920 to 0.97112. The best candidate retained minimum degree 3 and remained connected. This indicates multiple sparse alternatives can be found, but does not establish a unique or mathematically minimal graph.

## Interpretation
Importance-guided pruning preserves the tested DNLS behavior better than random pruning, even on held-out seeds. However, similarity declines with sparsification, and connectivity failure appears by the tested 24-edge removal in the ranked sequence. There is no proof of a global minimum functional structure.

## Decision
The current evidence supports a graded trade-off between edge count and dynamic similarity, plus multiple candidate sparse structures. Next define a preregistered functional threshold and search under connectivity/minimum-degree constraints; distinguish a minimum for a chosen metric from a true minimum functional organization.
