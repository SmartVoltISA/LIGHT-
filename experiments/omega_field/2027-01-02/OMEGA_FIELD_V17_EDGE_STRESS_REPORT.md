# Ω-FIELD v1.7 — Candidate-edge stress benchmark

Date: 2027-01-02

## Purpose
Stress-test proximity-based temporal candidate relations against synthetic
ground truth. This evaluates candidate-edge precision/recall only; it does not
establish physical identity, causality, or relations in a real field.

## Method
- 40 deterministic seeds per condition.
- Conditions: clean, noisy, high_noise.
- Detection misses and false detections are introduced.
- Position thresholds: 0.5, 1.0, 1.5, 2.5; maximum temporal gap: one frame.
- Ground-truth edge: two detections belong to the same synthetic entity in
  adjacent frames.
- Negative control: independently randomized positions, preserving frame counts
  and detection composition while destroying coherent motion.
- Metrics: mean precision, recall, false-edge fraction, candidate count and
  negative-control candidate count.

## Results

| Condition | max_dx | Precision | Recall | False-edge fraction | Candidate edges | Negative-control edges |
|---|---:|---:|---:|---:|---:|---:|
| clean | 0.5 | 0.808 | 1.000 | 0.192 | 63.7 | 10.0 |
| clean | 1.0 | 0.694 | 1.000 | 0.306 | 76.1 | 19.3 |
| clean | 1.5 | 0.592 | 1.000 | 0.408 | 89.6 | 28.3 |
| clean | 2.5 | 0.468 | 1.000 | 0.532 | 110.7 | 46.2 |
| noisy | 0.5 | 0.722 | 0.927 | 0.278 | 55.5 | 12.2 |
| noisy | 1.0 | 0.595 | 1.000 | 0.405 | 74.5 | 24.2 |
| noisy | 1.5 | 0.490 | 1.000 | 0.510 | 90.0 | 35.4 |
| noisy | 2.5 | 0.370 | 1.000 | 0.630 | 116.5 | 57.4 |
| high_noise | 0.5 | 0.601 | 0.680 | 0.399 | 41.2 | 14.4 |
| high_noise | 1.0 | 0.511 | 0.948 | 0.489 | 67.3 | 28.5 |
| high_noise | 1.5 | 0.423 | 0.998 | 0.577 | 85.4 | 41.1 |
| high_noise | 2.5 | 0.311 | 1.000 | 0.689 | 114.3 | 64.9 |

## Interpretation
1. Increasing the distance threshold recovers true edges but admits more false
   candidates.
2. Under high noise, a tight threshold loses true edges (recall 0.680 at 0.5).
   A wider threshold restores recall but precision falls (0.311 at 2.5).
3. Randomized-position controls still produce candidate edges. Candidate count
   alone is therefore not evidence of meaningful temporal structure.
4. No universally best threshold was established.
5. These are synthetic benchmark outcomes, not measurements from NLS field
   simulations or physical experiments.

## Limitations
- Synthetic entities have simple approximately linear trajectories.
- The benchmark tests adjacent-frame edges only.
- The detector is a simple position gate; it does not use mass/width features,
  motion models, global assignment, or calibrated uncertainty.
- False detections are spatially uniform; real clutter may be structured.
- Randomized positions do not model every plausible null.

## Decision
v1.7 shows sensitivity to threshold choice and noise. Keep edges marked as
candidates, not facts. Do not promote candidate links to persistent relation
identity. Next test structured clutter, variable motion, nonuniform density,
and longer temporal gaps before changing the core relation mechanism.
