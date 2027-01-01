# Ω-FIELD v1.3 — Multi-hypothesis tracking prototype

Date: 2027-01-02  
Scope: synthetic labelled observations only; 40 deterministic seeds per scenario (120 runs). No NLS field detector or physical identity ground truth was involved.

## Changes from v1.2
- Maintains a beam of up to 8 competing global association histories.
- Uses a K-best approximation: solve the augmented assignment, then forbid each selected real edge in turn and resolve.
- Adds dummy assignments for missed tracks and new observations.
- Retains dormant track hypotheses for up to 4 frames.
- Separates track-hypothesis IDs from physical identity claims.
- Marks an observation UNRESOLVED when retained competing histories disagree on its track assignment.

This is a prototype, not a complete multiple-hypothesis tracking implementation. K-best enumeration is approximate and the beam can prune the correct history.

## Results
| Scenario | Runs | Mean identity switches | Mean fragmentations | Mean false-detection track IDs | Mean unresolved observations | Mean track-hypothesis IDs |
|---|---:|---:|---:|---:|---:|---:|
| Noisy crossing | 40 | 13.38 | 7.00 | 11.45 | 43.98 | 14.48 |
| Variable mass | 40 | 16.95 | 7.25 | 11.60 | 38.67 | 14.08 |
| Near-symmetric | 40 | 33.40 | 11.38 | 0.00 | 28.35 | 9.80 |

## Interpretation
v1.3 reduces fragmentation relative to the v1.2 stress candidate in these runs, but identity switches remain high. The near-symmetric case remains fundamentally ambiguous and produces many UNRESOLVED labels; however, the prototype still emits a best track-hypothesis history for evaluation. That history is not proven physical identity.

The false-detection track-ID count is not the number of false detections. UNRESOLVED is a diagnostic state based on disagreement among retained beam histories, not a calibrated probability or proof that identity is physically unknowable.

## Decision
Do not promote v1.3 as a reliable identity operator. It is an architectural prototype and regression baseline. Next iteration must improve K-best coverage, model clutter likelihood explicitly, and evaluate identity metrics only where observations make identity identifiable. In symmetric cases, evaluate abstention quality separately from switch count.

Physical identity continuity still requires an operational definition and validation against underlying NLS dynamics.
