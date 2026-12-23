# Ω-LIGHT-012 — State and organization controls
Date: 2026-12-23

## Question
Do apparent similarities after topology restoration reflect spatial organization, an unchanged one-point intensity distribution, or residual phase information?

## Protocol
2D periodic 8x8 DNLS toy model, 64 nodes, 128 edges, degree 4; gamma=0.25, coupling=1, RK4 dt=0.01. Initial field has two separated Gaussian amplitude peaks, weak random phase and complex noise. Six independent seeds. Formation 400 steps, topology intervention 240, recovery on original graph 240. Rewiring levels 0,1,2,4,8,16,32 accepted degree-preserving double-edge swaps.

Three conditions:
1. topology_restored: evolve on rewired topology, then restore original topology and continue;
2. spatial_shuffle_control: randomly permute the recovered intensity values, preserving the exact histogram while destroying spatial arrangement;
3. phase_randomized_control: preserve recovered amplitude, randomize phases uniformly, then evolve on intact topology for 240 steps.

Metrics: density Pearson correlation, Jensen-Shannon-derived histogram similarity, spatial autocorrelation similarity, rank correlation, Jaccard overlap of top 8 peaks and bottom 8 troughs.

## Mean results (6 seeds)
| Swaps | Recovery corr | Recovery hist | Recovery spatial AC | Recovery rank | Peak Jaccard | Trough Jaccard |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 1 | 0.948 | 0.903 | 0.982 | 0.926 | 0.425 | 0.756 |
| 2 | 0.849 | 0.900 | 0.948 | 0.807 | 0.280 | 0.591 |
| 4 | 0.691 | 0.880 | 0.808 | 0.672 | 0.189 | 0.466 |
| 8 | 0.499 | 0.859 | 0.644 | 0.500 | 0.153 | 0.325 |
| 16 | 0.253 | 0.860 | 0.528 | 0.240 | 0.068 | 0.194 |
| 32 | 0.238 | 0.841 | 0.538 | 0.212 | 0.163 | 0.147 |

At 32 swaps, spatial-shuffle control has histogram similarity 0.841 by construction (same histogram as recovered field), but density correlation 0.100 and spatial autocorrelation similarity 0.074. Phase-randomized control at 32 swaps: density correlation 0.058, histogram similarity 0.799, spatial autocorrelation similarity -0.020. At zero swaps, phase randomization already drives density correlation to approximately zero, demonstrating that phase is dynamically consequential in this model.

## Interpretation
The controls separate three things:
- the intensity histogram is a one-point statistic and does not encode where peaks and troughs are;
- spatial shuffling preserves that histogram but destroys spatial correlations;
- phase randomization preserves instantaneous amplitude but changes subsequent DNLS evolution, showing that phase information affects later intensity patterns.

The topology-restored trajectories retain more spatial organization than either negative control at the same rewiring levels, but the retained similarity declines with increasing swaps. Peak overlap is especially sensitive: after one swap it is already 0.425, despite high global density and autocorrelation similarity. This warns against relying on a single global score.

## Limitations
Six seeds, one heterogeneous initial profile, one graph family and one parameter set. Histogram similarity is based on fixed-bin Jensen-Shannon divergence; spatial autocorrelation and peak/trough overlap are finite-grid descriptors. This is a DNLS numerical experiment, not a physical claim about vacuum or light. No broad generalization is warranted.

## Decision
The evidence supports a distinction among state configuration, spatial organization, intensity statistics and phase. It does not show that the system autonomously reconstructs organization. Next test multiple initial profiles and parameter regimes, with preregistered thresholds and explicit uncertainty intervals.
