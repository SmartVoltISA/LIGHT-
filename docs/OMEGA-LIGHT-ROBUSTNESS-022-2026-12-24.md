# OMEGA-LIGHT-ROBUSTNESS-022
Date: 2026-12-24

## Question
Does the Ω-LIGHT-021 alternative topology remain similar when spatial initial conditions, perturbations and coupling strength change?

## Model
2D periodic DNLS, 8×8 (64 nodes), 128 undirected edges, degree 4, γ=0.25, RK4 dt=0.01. Base graph is the periodic square lattice. Alternative removes (3,4) and (48,49), adds (3,49) and (4,48), preserving every node degree and total edge count.

## Protocol
Three spatial intensity templates: two localized peaks, one localized peak, and periodic stripe-like field. Four conditions: no added perturbation, localized amplitude reduction, localized phase shift, and distributed phase noise. Coupling C = 0.5, 1, 2. Eight seeds per combination. Compare 30, 60, 120 integration steps. Total 3×4×3×8×3 = 864 comparisons. Score is the mean of absolute Pearson correlation between intensity patterns and global-phase-invariant complex-state overlap.

## Results
Across 288 comparisons per horizon, mean score was 0.994527 at 30 steps, 0.989869 at 60 steps, and 0.959842 at 120 steps. At 120 steps, coupling 0.5 mean = 0.987734, coupling 1 mean = 0.984400, coupling 2 mean = 0.907392. The two localized-peak families remained high at 120 steps (means 0.994403 and 0.995137). The periodic stripe-like family fell to 0.889986 at 120 steps. Minimum observed score was 0.645372.

Maximum relative norm drift in the conservation check was 3.28e-9.

## Interpretation
The alternative topology is robust for the two localized-peak families tested, but it is not generally equivalent. The periodic stripe-like state exposes a failure mode, especially at stronger coupling and longer evolution. Similarity at short horizons cannot be used as proof of long-horizon functional equivalence.

## Limitations
One DNLS model, one alternative graph, fixed nonlinearity, finite seeds, and a composite score. Coupling C is a model parameter sensitivity, not literal physical time scaling. No inference about physical vacuum or nature generally.

## Decision
Classify this alternative as conditionally equivalent for the tested localized states, not universally interchangeable. Next search for topologies that meet preregistered minimum performance across all spatial families and perturbations, then validate on independent seeds.
