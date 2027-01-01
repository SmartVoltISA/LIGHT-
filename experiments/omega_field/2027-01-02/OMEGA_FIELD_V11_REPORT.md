# Ω-FIELD v1.1 — Identity memory and lineage hypotheses

Date: 2027-01-02  
Scope: synthetic, ground-truth-labelled benchmark. This is not an NLS field validation.

## Implemented

- Bounded dormant memory: unmatched tracks remain eligible for re-identification for up to 5 frames.
- Motion prediction: position is extrapolated using the last estimated velocity.
- Association confidence: a heuristic score based on the margin between the best and second-best feasible costs; re-identification confidence is discounted.
- Lineage hypotheses: count transitions with spatial proximity and approximate mass conservation produce split/merge candidate records.
- Parent identities are retired when a split/merge candidate is emitted; descendants receive new track IDs.
- Every lineage event is explicitly marked `hypothesis_not_fact`.

## Benchmark results

| Scenario | Observations | Track IDs | Identity switches | Fragmentations |
|---|---:|---:|---:|---:|
| Free motion | 62 | 2 | 0 | 0 |
| Crossing | 62 | 2 | 0 | 0 |
| Occlusion (4 frames) | 58 | 2 | 0 | 0 |
| Birth/death | 37 | 2 | 0 | 0 |
| Split/merge | 43 | 4 | 0 | 0 |

Two lineage hypotheses were emitted in the split/merge case:
- frame 10: parent track 1 → child tracks 2 and 3;
- frame 22: parent tracks 2 and 3 → child track 4.

## Interpretation

The dormant memory fixes the v1.0 occlusion failure in this four-frame synthetic gap. All five deterministic synthetic cases have zero identity switches and zero fragmentations under the benchmark's supplied labels.

The split/merge detector is still a heuristic. It relies on a one-to-two or two-to-one observation-count transition, spatial proximity and approximate mass conservation. Its confidence is not calibrated as a probability. A confidence near 1.0 means only that the synthetic mass ratio is near 1.0; it is not a 100% probability that a physical split or merge occurred.

The association confidence is also heuristic, not statistically calibrated. This benchmark uses clean noiseless observations and does not test false peaks, noisy measurements, close symmetric collisions, or real NLS detector output.

## Decision

v1.1 passes the current deterministic synthetic acceptance tests. Do not claim physical identity continuity or general split/merge recognition. Next required tests: noisy detections, false positives, missed detections, ambiguous symmetric crossings, variable mass, and a calibration study for confidence.

