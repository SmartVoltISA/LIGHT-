# OMEGA-LIGHT-PAIRWISE-EDGE-INTERACTIONS-032
**Date:** 2026-12-24  
**Status:** exploratory computational result; not a physical claim.

## Question
Can two edges have a joint effect that differs from the sum of their individual effects?

## Protocol
- Model: 2D periodic DNLS lattice, 8×8 (64 nodes, 128 edges), RK4, dt=0.01.
- Training: 8 scenarios, gamma=0.25, C=0.7/1.4.
- Held-out: 12 deterministic evenly spaced scenarios sampled from a 48-scenario set; gamma=0.15/0.35, C=0.5/1.8.
- Probe: 12 edges sampled evenly from the 24-edge probe set; all 66 unique pairs.
- Intervention: remove one edge or a pair during steps 1–30, restore, evolve to step 200.
- Damage: 1 minus the mean of (absolute Pearson correlation of intensity patterns) and (global-phase-invariant complex-state overlap).
- Pair interaction: pair damage − (single damage of edge A + single damage of edge B). Positive = super-additive; negative = sub-additive.

## Results
- 66 pairs screened.
- Train-to-held-out Spearman rank correlation of interaction: **0.3741** (p=0.00197).
- Train-to-held-out rank correlation of total pair damage: **0.2613** (p=0.0341).
- Mean held-out interaction: **−0.001917**; median: **−0.001834**.
- Only **3/66** pairs had positive mean interaction; **63/66** were negative.

### Largest positive interactions in held-out cases
| Edge A | Edge B | Pair damage | Additive expectation | Interaction |
|---|---|---:|---:|---:|
| (7,15) | (23,31) | 0.012878 | 0.011984 | +0.000895 |
| (3,11) | (12,13) | 0.020326 | 0.019978 | +0.000348 |
| (7,15) | (62,63) | 0.014147 | 0.014055 | +0.000092 |

### Strongest sub-additive interactions
| Edge A | Edge B | Pair damage | Additive expectation | Interaction |
|---|---|---:|---:|---:|
| (12,13) | (45,46) | 0.022521 | 0.028227 | −0.005706 |
| (0,1) | (12,13) | 0.024009 | 0.029206 | −0.005198 |
| (3,11) | (7,15) | 0.011322 | 0.015431 | −0.004110 |

## Interpretation
In this DNLS setup, pair effects are predominantly sub-additive under the chosen damage metric. A pair's combined effect is therefore not reliably reconstructed by simply summing its two single-edge effects. The positive interaction ranking transfers from training to held-out cases only moderately (rho≈0.37); it is a weak-to-moderate signal, not a dependable universal ranking.

Sub-additivity is not automatically evidence of beneficial cooperation: the damage metric is bounded and nonlinear, and overlapping dynamical effects can reduce the combined score. The result supports testing edge pairs and higher-order interactions rather than relying exclusively on single-edge importance.

## Limitations
Only 12 edges/66 pairs, 8 training cases and 12 held-out cases were evaluated. The held-out cases are an evenly spaced subset of the 48-case generator, not an independent external dataset. Conclusions depend on the intervention window, final horizon, model and composite metric. No claim about physical light, vacuum, or real-world networks follows.

## Reproduction
Run from repository root:
```bash
python experiments/pairwise_edge_interactions_032.py
```
Requires NumPy, SciPy and pandas, plus `experiments/temporal_edge_influence_031.py`.
