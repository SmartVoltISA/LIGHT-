# Ω-FIELD v1.0 — Synthetic identity benchmark

Date: 2027-01-02  
Scope: controlled association test, separate from NLS field simulation.

## Purpose

Check whether the current prediction + Hungarian assignment baseline preserves labelled identities in simple synthetic observations where ground truth is known. This does not validate physical identity in a nonlinear Schrödinger field.

## Test design

Five cases, 31 frames each:
- free_motion: two entities move at constant velocity.
- crossing: two entities move toward and through each other.
- occlusion: entity A is unobserved for four frames, then reappears.
- birth_death: two entities have different visible lifetimes.
- split_merge: a parent P is replaced by daughters D1/D2, which are later replaced by merged entity M.

The tracker uses predicted position, log-mass difference, width difference, a distance gate of 3.5 and assignment cost threshold 3.0.

## Results

| Case | Ground-truth labels | Observations | Track IDs | Identity switches | Fragmentations |
|---|---:|---:|---:|---:|---:|
| free_motion | 2 | 62 | 2 | 0 | 0 |
| crossing | 2 | 62 | 2 | 0 | 0 |
| occlusion | 2 | 58 | 3 | 1 | 1 |
| birth_death | 2 | 37 | 2 | 0 | 0 |
| split_merge | 4 | 43 | 4 | 0 | 0 |

## Interpretation

1. Free motion and crossing pass this deterministic synthetic test: the tracker retained two IDs and produced no identity switches.
2. Occlusion fails continuity: the returning entity receives a new track ID. This is expected from the current implementation because unmatched tracks are discarded after each frame; there is no dormant-track memory or re-identification window.
3. Birth/death case has no identity switch in the labelled entities. This does not prove correct semantic birth/death detection; the labels and observation windows were supplied by the generator.
4. Split/merge is not solved by the tracker. Four labels (P, D1, D2, M) are intentionally distinct phases of a lineage. The current tracker does not create parent-child relations. A separate lineage schema check passed, but that is only a data-contract check, not event detection.

## Limitations

- Observations are clean and noiseless; no peak detector is involved.
- Crossing trajectories are smooth and have stable mass/width features.
- The benchmark does not establish how identical solitons should be individually labelled during a physical collision.
- No thresholds were tuned against a held-out dataset.
- A successful synthetic test is necessary but not sufficient for NLS identity claims.

## Decision

Do not call Ω-FIELD identity tracking complete. The next engineering increment should add:
- dormant tracks with a bounded re-identification window;
- uncertainty-aware matching using predicted position and velocity;
- explicit ambiguity state when multiple assignments have similar cost;
- lineage event objects for split/merge, with parent IDs, child IDs, event time and confidence;
- tests with noise, missed detections, false peaks and near-symmetric crossings.

Status: baseline benchmark executed; occlusion continuity and split/merge lineage remain unimplemented.
