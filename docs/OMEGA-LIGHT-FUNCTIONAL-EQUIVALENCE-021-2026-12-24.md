# OMEGA-LIGHT-FUNCTIONAL-EQUIVALENCE-021
Date: 2026-12-24

## Question
Can a different relationship configuration preserve network dynamics better than ordinary random rewiring, even when individual edges differ?

## Model
2D periodic DNLS, 8×8 nodes, 128 undirected edges, degree 4, coupling 1, γ=0.25, RK4 dt=0.01. Initial field contains two spatial intensity peaks; seeds vary weak phase noise.

## Search and holdout
Seeds 0–3 were used for candidate selection. 720 degree-preserving alternatives were generated: 240 each with 1, 2, and 4 double-edge swaps. The objective averaged, over snapshots 20, 40, 60, spatial intensity-pattern correlation and global-phase-invariant complex-state overlap. The best candidate was then evaluated on held-out seeds 4–11. Random one-swap controls: 60 per held-out seed. A longer-horizon check used snapshots 40, 80, 120 and 30 random one-swap controls per held-out seed.

## Result
The selected alternative used one double-edge swap, changing four edge entries: (3,4), (3,49), (4,48), (48,49). It retained 128 edges and degree 4 at all 64 nodes.

Held-out mean score at 20/40/60: 0.9999910. Random one-swap per-seed median controls averaged 0.9983536. The selected graph beat the random-control median in all 8 held-out seeds; paired Wilcoxon p=0.0078125.

At longer horizon 40/80/120, selected graph mean score was 0.9995613 versus mean per-seed random-control medians 0.9896245; selected graph won in 8/8 seeds (paired Wilcoxon p=0.0078125).

## Interpretation
This is positive evidence that a non-identical relationship configuration can be functionally substitutable in this DNLS model and tested initial-condition family. It is not proof that arbitrary networks have equivalent alternatives or that the original graph is redundant in every function. Candidate search was finite and the same metric family informed selection and evaluation; held-out phase-noise seeds reduce but do not eliminate metric bias.

## Next test
Vary the spatial initial condition family, not just phase noise; test targeted perturbation-response equivalence and compare phase-sensitive trajectories at finer temporal resolution. Define acceptance thresholds before candidate search.

No claim is made about physical vacuum or nature in general.
