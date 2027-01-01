# Ω-FIELD v1.2 — Stress test report

Date: 2027-01-02  
Scope: 40 deterministic random seeds per stress scenario; 120 runs total. Synthetic observations only. No NLS field detector was involved.

## Stress scenarios
1. Noisy crossing: position noise σ=0.13, mass noise log-σ=0.12, width noise σ=0.06, 8% missed detections and false-positive detections in 25% of frames.
2. Variable mass: smoothly varying mass and width, same noise family, 6% missed detections and false positives in 25% of frames.
3. Near-symmetric crossing: two entities with identical nominal mass and width, position noise σ=0.22, 3% missed detections. This is intentionally ambiguous.

The tested candidate tracker uses predicted position, mass/width differences, a bounded dormant window of 3 frames, and an abstention rule for near-equal assignment costs.

## Results (mean over 40 seeds)

| Scenario | Identity switches | Fragmentations | False-detection track IDs | Total track IDs |
|---|---:|---:|---:|---:|
| Noisy crossing | 15.92 | 13.88 | 11.85 | 23.10 |
| Variable mass | 23.55 | 20.75 | 12.05 | 29.22 |
| Near-symmetric crossing | 30.12 | 24.20 | 0.00 | 22.50 |

## Interpretation

The stress test fails. The simple association rule that passed clean deterministic cases is not robust to noisy measurements, false detections, and changing component properties. The near-symmetric case exposes a fundamental ambiguity: when observable features are nearly identical, the tracker cannot reliably preserve individual labels through crossing. The current abstention rule does not solve this; it can increase fragmentation and new IDs.

The reported confidence values are heuristic scores and are not calibrated probabilities. A false detection can still receive a track ID. The number of false-detection track IDs is not the number of false detections.

## Decision

Do not promote this candidate as a reliable identity operator. Keep v1.1 as the clean synthetic baseline and preserve this failure report as a regression target.

Required next redesign:
- use multi-frame track hypotheses rather than greedy frame-to-frame association;
- include explicit missed-detection and false-positive costs;
- maintain competing assignments when costs are close instead of forcing one;
- separate observation identity, track hypothesis identity, and lineage identity;
- calibrate confidence against labelled held-out simulations;
- report an explicit unresolved-identity state for observationally indistinguishable collisions.

A physical identity claim requires a declared operational definition and evidence from the underlying field dynamics, not merely tracker continuity.
