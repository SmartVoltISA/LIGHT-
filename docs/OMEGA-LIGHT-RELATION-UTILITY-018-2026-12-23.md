# OMEGA-LIGHT-RELATION-UTILITY-018
Date: 2026-12-23. Status: 48 numerical runs completed; matched-time reference used.

## Question
Can a network recover useful organization by remembering which relations were predictive, rather than merely remembering co-fluctuation or matching current node values?

## Protocol
- 2D periodic 8×8 focusing DNLS toy model: 64 nodes, 128 undirected edges, degree 4.
- C=1, γ=0.25, RK4, dt=0.01; eight seeds and six modes (48 runs).
- Formation: 180 steps; retain 81 snapshots for relation learning.
- Damage: 12 degree-preserving swaps followed by 100 evolution steps.
- Recovery: 16 accepted swaps, each followed by 10 evolution steps; 25 candidate swaps per decision.
- All modes share the same damaged topology/state for a given seed. Recovery algorithms do not receive the original edge list.
- Intact reference is advanced by 260 post-formation steps (100 damage-period + 160 recovery-period), matching elapsed time.

## Mechanisms
- damaged: no recovery rewiring.
- random: random valid degree-preserving rewiring.
- local: connect endpoints with similar current intensity.
- co_memory: maximize correlation of historical intensity changes.
- utility_memory: pre-damage lag-one standardized intensity prediction, symmetrized; score = 0.75 positive predictive association + 0.25 positive co-fluctuation.
- anti_utility: prefer low learned utility (negative control).
The learned score is predictive association, not causal proof that an edge is useful.

## Results (means over 8 seeds)
| Mode | Final-state correlation | Spatial autocorrelation correlation | Mean absolute PR error |
|---|---:|---:|---:|
| Damaged | 0.361 | 0.788 | 10.845 |
| Random | 0.233 | 0.769 | 10.709 |
| Local | 0.304 | 0.788 | 10.720 |
| Co-memory | 0.270 | 0.900 | 11.335 |
| Utility-memory | 0.316 | 0.803 | 11.565 |
| Anti-utility | 0.288 | 0.581 | 11.641 |

## Paired bootstrap vs damaged control
10,000 paired resamples over 8 seeds; exploratory 95% intervals.
| Mode | State difference [95% CI] | Positive seeds | Spatial difference [95% CI] |
|---|---:|---:|---:|
| Random | -0.128 [-0.207,-0.041] | 1/8 | -0.019 [-0.274,+0.226] |
| Local | -0.057 [-0.095,-0.024] | 1/8 | -0.000 [-0.102,+0.129] |
| Co-memory | -0.091 [-0.163,-0.015] | 1/8 | +0.112 [-0.034,+0.314] |
| Utility-memory | -0.045 [-0.114,+0.021] | 2/8 | +0.015 [-0.097,+0.146] |
| Anti-utility | -0.073 [-0.129,-0.020] | 2/8 | -0.207 [-0.573,+0.096] |

## Interpretation
No tested recovery mechanism improved final-state similarity over simply leaving the damaged topology unchanged. Random, local and co-memory rules were worse on this primary metric in this sample. Utility-memory was also lower on average, but its interval includes zero. Co-memory preserved the selected spatial-autocorrelation descriptor better on average, but its interval includes zero and its final-state similarity worsened. Anti-utility was worse on final-state similarity and markedly lower on spatial similarity, directionally suggesting the learned score carries information; this does not establish causal utility.

## Integrity and limits
48 runs; maximum relative norm drift 8.94e-9. All graphs retained 128 edges and degree 4; each adaptive mode completed 16 swaps. Only 8 seeds, one graph size, one initial-condition family and one DNLS regime. Candidate swaps are sampled. Pairwise predictive association is not causation. DNLS is a mathematical toy model, not evidence about vacuum or physical photons.

## Decision
The relation-utility hypothesis is **not confirmed** in this experiment. Historical predictive associations did not enable autonomous recovery. Next, test causal edge utility through controlled edge ablation/restoration, more seeds, multiple γ values and history windows.
