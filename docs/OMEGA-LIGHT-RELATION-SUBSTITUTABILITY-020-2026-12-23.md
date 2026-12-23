# OMEGA-LIGHT-RELATION-SUBSTITUTABILITY-020
Date: 2026-12-23

## Question
Can an influential relationship be replaced while preserving the network's spatial intensity state?

## Protocol
2D periodic DNLS toy model, 8×8 nodes, 128 undirected edges, degree 4, coupling 1, γ=0.25, RK4 dt=0.01. Per seed, the highest historical co-fluctuation/lagged-correlation edge is selected. Replacement uses a degree-preserving double-edge swap. The best of 300 sampled proposals maximizes historical absolute intensity correlation on the two new edges; random valid replacement is the control. A two-swap case adds another valid degree-preserving swap. Metric: Pearson correlation of final node-intensity vectors against the intact graph.

## Results
At 30 steps (8 seeds), mean correlation: removal 0.99826; best-scored single replacement 0.99507; random single replacement 0.99736; two swaps 0.99291.

At 60 steps (16 seeds): removal 0.97271; best-scored single replacement 0.95231; random single replacement 0.97164; two swaps 0.93133. Best-scored replacement did not outperform random (paired mean difference −0.01934; Wilcoxon p=0.562). Two swaps were worse than the best single replacement in 15/16 seeds (mean difference −0.02097; p=0.0064).

## Interpretation and limits
The tested historical score did not identify substitutes that reliably preserve the later spatial intensity pattern. Extra rewiring generally increased divergence. This does not prove any edge universally irreplaceable. Candidate search is bounded; the score is only a proxy; final intensity correlation ignores phase and trajectory-level equivalence. This is one toy model, not evidence about physical vacuum or nature in general.

## Decision
Do not label links “irreplaceable” from this test. Next define functional equivalence independently using multi-step input/output response, phase-sensitive trajectories and robustness under perturbation, then search substitute motifs under degree and edge-count controls.