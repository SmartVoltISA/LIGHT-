# OMEGA-LIGHT-MECHANISM-SCREEN-015
Date: 2026-12-23
Status: executed in Python; 64 main runs; source, test, results and report saved.

## Research question
Which mechanisms best preserve a spatial intensity configuration when a network's links are rewired: instantaneous intensity matching, historical intensity co-fluctuation, phase-rate correlation, phase locking, a combination, random rewiring, or an anti-temporal negative control?

## Operational hypothesis
Organization in this DNLS network depends on relations among nodes, and not only on node values in isolation. This screen tests a narrow operational consequence: rewiring rules using relational information should preserve the final intensity pattern better than random rewiring. This is not a test of physical vacuum or a universal law of nature.

## Model and protocol
- 2D periodic 8×8 square lattice; 64 nodes, 128 undirected edges, degree 4.
- Focusing DNLS toy model; coupling C=1, nonlinearity γ=0.25, RK4, dt=0.01.
- Initial state: two smooth intensity peaks and weak random phase perturbation.
- 250 formation steps, then 31 complex-state snapshots for history.
- 24 accepted double-edge swaps per rewired run; after each swap, 25 evolution steps.
- 30 candidate swaps sampled per decision.
- Eight independent seeds; eight modes; 64 runs.
- Every rewired mode preserves edge count and degree sequence.

## Mechanisms compared
1. Fixed: unchanged topology, reference trajectory.
2. Random: random valid degree-preserving double-edge swaps.
3. Instant: select new endpoint pairs minimizing current intensity mismatch.
4. Temporal-I: maximize correlation between historical intensity increments.
5. Phase-rate: maximize correlation between temporal unwrapped phase increments.
6. Phase-lock: maximize the phase-locking value of endpoint phase differences over the history window.
7. Combined: equal-weight mean of the intensity-increment, phase-rate and phase-lock scores.
8. Anti: minimize historical intensity-increment correlation (negative control).

## Results
Metric: Pearson correlation of final site-intensity vector against the fixed-topology trajectory for the same seed. Higher means greater resemblance to that reference, not greater organization in every possible sense.

| Mode | Mean | SD |
|---|---:|---:|
| Fixed | 1.000 | 0.000 |
| Instant | 0.398 | 0.263 |
| Temporal-I | 0.202 | 0.240 |
| Combined | 0.182 | 0.146 |
| Random | 0.099 | 0.164 |
| Phase-lock | 0.098 | 0.090 |
| Phase-rate | 0.067 | 0.181 |
| Anti | 0.053 | 0.136 |

Paired seed bootstrap (10,000 resamples):
- Instant minus random: +0.299; 95% interval [+0.108, +0.471]; positive in 7/8 seeds.
- Temporal-I minus random: +0.103; interval [-0.046, +0.267]; positive in 5/8 seeds.
- Phase-rate minus random: -0.032; interval [-0.193, +0.133]; positive in 4/8 seeds.
- Phase-lock minus random: -0.001; interval [-0.140, +0.143]; positive in 3/8 seeds.
- Combined minus random: +0.083; interval [-0.067, +0.223]; positive in 6/8 seeds.
- Instant minus phase-lock: +0.300; interval [+0.130, +0.472]; positive in 7/8 seeds.

Numerical integrity:
- 64 completed runs.
- Maximum relative norm drift: 6.76×10⁻⁸.
- All runs retained 128 edges and degree 4.
- Every rewired run completed 24 accepted swaps.

## Interpretation
**Partial support for the relational-organization hypothesis in this model.** Rewiring is not neutral: different selection rules produce materially different final states. Instantaneous intensity matching was the strongest adaptive rule and exceeded random rewiring in this screen. Temporal intensity history showed a positive average difference over random, but its interval includes zero. Phase-rate and phase-lock rules did not outperform random here. The equal-weight combined score did not outperform instant or establish a reliable advantage over random.

The result argues against the simple claim that "more history or more signals automatically improves organization." The useful signal depends on how the relation is measured and on whether the adaptation objective aligns with the outcome being evaluated.

## What is and is not established
Supported within this specific numerical model:
- topology changes can strongly alter the subsequent intensity pattern even when edge count and node degree are preserved;
- the choice of rewiring rule matters;
- the tested instantaneous intensity-matching rule performed best among the adaptive rules;
- tested temporal and phase-based scores did not show robust superiority over random.

Not established:
- that the universe, vacuum, or real photons obey this model;
- that phase is unimportant in general;
- that the instantaneous rule is universally optimal;
- that a network's final-state resemblance is equivalent to its self-organization, resilience, or recovery.

## Important methodological limits
Only eight seeds, one graph size, one initial-condition family, one coupling and one nonlinearity strength were used. The paired bootstrap intervals are exploratory with small n. The search samples candidate swaps rather than globally optimizing all possible rewirings. The phase-lock score is a pairwise temporal consistency statistic, not a complete phase-dynamics theory. A broader parameter sweep was attempted but exceeded the execution window and is not reported as completed.

## Decision
Keep the broad relational hypothesis open and partially supported in the DNLS network setting. Do not promote temporal memory or phase coherence as established organizing mechanisms. The next preregistered experiment should increase seeds, vary γ and history window, separate topology adaptation from phase-state perturbation, and evaluate both final-state similarity and independent structural measures (participation ratio, spatial autocorrelation, localization and recovery after perturbation).
