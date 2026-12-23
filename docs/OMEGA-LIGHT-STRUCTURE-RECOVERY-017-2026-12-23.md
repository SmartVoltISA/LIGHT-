# OMEGA-LIGHT-STRUCTURE-RECOVERY-017
Date: 2026-12-23. Status: 72 numerical runs completed in Python; source, tests, summary results and report committed.

## Question
Can a damaged network recover organization without being given its original topology? Compared mechanisms: no adaptation, random rewiring, local intensity matching, memory of pre-damage interactions, global feedback from a scalar descriptor, and a multilevel combination.

## Matched protocol
- 2D periodic 8×8 DNLS toy network: 64 nodes, 128 undirected edges, degree 4.
- Focusing nonlinearity γ=0.25, coupling C=1, RK4, dt=0.01.
- Two smooth intensity peaks with weak phase noise; 250 formation steps.
- Damage: 12 degree-preserving double-edge swaps, followed by 100 evolution steps.
- Recovery: 24 accepted swaps, each followed by 15 evolution steps; 40 candidate swaps sampled per decision.
- 12 seeds × 6 modes = 72 runs.
- For each seed, all modes used exactly the same damaged graph and post-damage state.
- Recovery mechanisms were not given the original edge list.
- Every graph retained 128 edges and degree 4.

## Mechanisms
- damaged: no adaptation.
- random: random valid degree-preserving swaps.
- local: connect endpoints with similar current intensity.
- memory: use a pre-damage matrix of pairwise correlations between intensity increments; this remembers dynamical affinity, not old edges.
- global: match a scalar target, the pre-damage mean intensity mismatch across edges; no original topology is exposed.
- multilevel: weighted combination of local (0.4), memory (0.3), and global (0.3) scores.

## Results
Metric meanings: state correlation compares final site intensities to the pre-damage baseline; spatial autocorrelation correlation compares five selected spatial lags; histogram similarity uses common bin edges for both distributions; PR error is absolute participation-ratio difference.

| Mode | State correlation | Spatial autocorrelation | Histogram similarity | PR absolute error |
|---|---:|---:|---:|---:|
| Damaged | -0.098 | 0.862 | 0.508 | 2.372 |
| Random | -0.055 | 0.450 | 0.505 | 2.766 |
| Local | -0.090 | 0.630 | 0.479 | 3.419 |
| Memory | -0.032 | 0.629 | 0.521 | 3.013 |
| Global | -0.069 | 0.619 | 0.505 | 4.018 |
| Multilevel | -0.046 | 0.850 | 0.508 | 3.124 |

## Paired bootstrap versus damaged control
10,000 paired resamples over 12 seeds. All intervals below are 95% exploratory intervals.

| Mode | State-correlation difference (95% CI) | Positive seeds | Spatial-autocorrelation difference (95% CI) |
|---|---:|---:|---:|
| Random | +0.043 [-0.084, +0.173] | 7/12 | -0.413 [-0.591, -0.241] |
| Local | +0.008 [-0.079, +0.083] | 8/12 | -0.233 [-0.411, -0.076] |
| Memory | +0.066 [-0.037, +0.159] | 8/12 | -0.234 [-0.402, -0.078] |
| Global | +0.029 [-0.066, +0.123] | 8/12 | -0.243 [-0.461, -0.055] |
| Multilevel | +0.051 [-0.071, +0.172] | 7/12 | -0.012 [-0.092, +0.067] |

## Interpretation
1. No recovery mechanism demonstrated a statistically clear improvement in final-state correlation: every paired interval includes zero.
2. Memory had the largest mean state-correlation gain (+0.066) and was positive in 8/12 seeds, but uncertainty crosses zero. It is a candidate, not a confirmed mechanism.
3. Multilevel adaptation best retained the tested spatial-autocorrelation descriptor: 0.850 versus 0.862 in damaged control. The paired difference is small and uncertain. It did not restore the original state.
4. Local matching and the scalar global target did not show convincing recovery.
5. Random rewiring did not recover spatial organization.
6. A negative finding: these simple blind rules did not reliably reconstruct pre-damage organization.

## Integrity and limitations
- 72 runs; maximum relative norm drift 2.48×10⁻⁸.
- Edge count and degree sequence preserved; every adaptive run completed 24 swaps.
- Only 12 seeds, one graph size, one initial-condition family, and one nonlinear regime.
- Candidate swaps were sampled, not exhaustively searched.
- Global feedback uses one scalar, likely too compressed to represent full organization.
- DNLS is a mathematical toy model, not a physical vacuum or validated electromagnetic model.
- The current code stores pre-damage interaction history but does not retain an edge-by-edge topology blueprint.

## Decision
Autonomous recovery is not demonstrated. Temporal memory is the most promising candidate by mean state-correlation change; multilevel feedback best retained the selected spatial-autocorrelation descriptor. Neither is statistically established. Next test should use richer multi-timescale memory, multiple global descriptors, more seeds and independent evaluation of held-out stability.
