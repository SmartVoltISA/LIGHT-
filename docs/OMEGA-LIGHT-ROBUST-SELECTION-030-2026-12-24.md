# OMEGA-LIGHT-ROBUST-SELECTION-030
Date: 2026-12-24

## Question
Does selecting graph rewiring by worst-case or lower-tail robustness generalize better than selecting by mean similarity?

## Protocol
- 20 candidate graphs generated from a fixed seeded pool; each has four degree-preserving double-edge swaps from the 8x8 periodic 4-regular lattice.
- Training: 8 cases from four earlier spatial templates, gamma=0.25, C in {0.7,1.4}.
- Held-out: 48 cases from four new spatial templates, gamma in {0.15,0.35}, C in {0.5,1.8}, three seeds per combination.
- Metric: average of intensity-pattern absolute Pearson correlation and global-phase-invariant complex-state overlap at steps 30,100,200.
- Three selection objectives use training only: mean across all cases/horizons; worst individual training score; robust compromise q10 - 0.25*SD + 0.10*mean.
- All objectives select from the same 20 candidates.

## Held-out results
| Selector | Candidate | Mean @30 | Mean @100 | Mean @200 | Overall q10 | Overall minimum |
|---|---:|---:|---:|---:|---:|---:|
| Mean | 10 | 0.97603 | 0.93225 | 0.81218 | 0.74326 | 0.49267 |
| Training worst-case | 10 | 0.97603 | 0.93225 | 0.81218 | 0.74326 | 0.49267 |
| Robust compromise | 0 | 0.96515 | 0.89553 | 0.76736 | 0.69904 | 0.54092 |

Training-to-test rank correlations across the candidate pool:
- q10: 0.4232
- worst-case: -0.0235
- mean: 0.3023

The test-best candidate by q10 was candidate 8 (q10=0.85375); by absolute minimum it was candidate 1 (minimum=0.79432). These test-best candidates are descriptive only and were not selected for the reported selectors.

## Interpretation
The worst-case training objective selected the same candidate as mean maximization. The robust compromise selected a different graph, but it did not improve the held-out lower decile and had lower mean performance; it improved the single worst score modestly. Most importantly, the training worst-case ranking did not predict held-out worst-case ranking in this sample. Robust selection therefore did not generalize reliably.

## Limitations
Only 20 candidates from one seeded pool, 8 training cases and 48 held-out cases. The held-out set contains four new templates but only a small set of gamma/coupling values. This is a finite DNLS toy-model experiment, not a physical claim. No global optimum is established.
