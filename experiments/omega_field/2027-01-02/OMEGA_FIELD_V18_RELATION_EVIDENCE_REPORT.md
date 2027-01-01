# Ω-FIELD v1.8 — Relation Evidence Benchmark

Date: 2027-01-02

## Purpose
Test whether candidate temporal links improve when distance is combined with motion consistency, mass continuity, and width continuity. This is a synthetic benchmark; no physical relation or causality is inferred.

## Method
- 3 regimes: clean, noisy, severe noise.
- 3 motion scales: 0.5, 1.0, 2.0.
- 40 independent seeds per regime/scale (360 runs total).
- Candidate links span one or two frames.
- Fixed equal weights across distance, velocity, mass, and width evidence.
- Negative control independently randomizes positions and mass/width features while preserving hidden synthetic labels for scoring.
- Thresholds fixed before execution; no per-regime tuning.

## Results

| Regime | Scale | Precision | Recall | Negative-control precision | Null candidate edges |
|---|---:|---:|---:|---:|---:|
| clean | 0.5 | 0.556 | 1.000 | 0.239 | 8.3 |
| clean | 1.0 | 0.613 | 1.000 | 0.239 | 8.3 |
| clean | 2.0 | 0.699 | 1.000 | 0.239 | 8.3 |
| noisy | 0.5 | 0.628 | 0.996 | 0.105 | 17.8 |
| noisy | 1.0 | 0.638 | 0.995 | 0.105 | 17.8 |
| noisy | 2.0 | 0.685 | 0.991 | 0.105 | 17.8 |
| severe | 0.5 | 0.630 | 0.956 | 0.092 | 24.0 |
| severe | 1.0 | 0.632 | 0.955 | 0.092 | 24.0 |
| severe | 2.0 | 0.653 | 0.946 | 0.092 | 24.0 |

## Interpretation
1. Recall remains high (0.946–1.000), but precision is only 0.556–0.699. The detector still produces many false candidate edges.
2. Negative-control precision is lower (0.092–0.239) than in real synthetic sequences, indicating useful signal in this benchmark.
3. The negative control still produces candidate edges. A score is not proof of relation; the null model is not fully eliminated.
4. Increasing synthetic motion scale modestly improves precision while recall decreases slightly in noisy regimes. This is a property of this generator and these fixed gates, not a universal scaling law.
5. Abstention-band count is diagnostic only, not calibrated uncertainty or probability.

## Self-test
- Positive control: 42/42 true edges detected in deterministic low-noise test.
- Negative control: randomized feature sequence checked independently.
- Metric bounds and benchmark dimensions validated.

## Limitations / next work
- Hidden synthetic entity labels define ground truth; real observations do not provide these labels.
- Velocity feature uses adjacent-frame observations with the same hidden entity in the benchmark implementation. This makes the benchmark an upper-bound controlled test, not a deployable blind tracker.
- False detections have no persistent ground-truth identity.
- No calibration, real-field validation, occlusion lineage, or physical causality test.
- Next: remove privileged-label dependency from velocity estimation, add blind track-state prediction, and test against NLS observations with independently specified synthetic perturbations.

## Decision
v1.8 demonstrates that multi-feature evidence can separate structured synthetic sequences from a randomized null, but precision remains insufficient for treating candidate edges as reliable relations. Keep all edges hypothesis-only. Do not promote to physical identity or causality.
