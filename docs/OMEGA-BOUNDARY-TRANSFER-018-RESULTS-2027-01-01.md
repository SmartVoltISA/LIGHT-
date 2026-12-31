# Ω-BOUNDARY-TRANSFER-018 — held-out noise-response and threshold calibration

Date: 2027-01-01  
Status: EXECUTED — synthetic benchmark; no universal-law claim

## Design
- Three synthetic graph substrates: 16×16 periodic lattice, four-block stochastic block model, and four-module synthetic recurrent graph.
- 256 nodes per domain; training seeds 100–129 (30); held-out test seeds 200–249 (50).
- Noise amplitude a=0.00…0.80 in increments of 0.05; independent uniform node perturbations in [−a,+a].
- Reference node states are encoded as −0.5/+0.5 before noise. Fixed threshold q=0.
- Calibration searches q from −0.30 to +0.30 in increments of 0.025 on training seeds, separately for each domain and noise amplitude. Selected thresholds are evaluated only on held-out seeds.
- Primary metric: median edge-boundary F1. Secondary metric: median node balanced accuracy. Result JSON retains IQRs.

## Held-out results
First sampled noise amplitude where median boundary F1 falls below 0.80:

| Domain | Fixed q=0 | Calibrated q |
|---|---:|---:|
| Physical-field lattice | 0.55 | 0.55 |
| Information SBM | 0.60 | 0.60 |
| Synthetic AI graph | 0.65 | 0.65 |

Selected held-out medians:

| Domain | Noise | Boundary F1 fixed | Boundary F1 calibrated | Node balanced accuracy |
|---|---:|---:|---:|---:|
| Lattice | 0.55 | 0.563 | 0.592 | 0.955 |
| Lattice | 0.60 | 0.403 | 0.431 | 0.916 |
| SBM | 0.55 | 0.807 | 0.821 | 0.953 |
| SBM | 0.60 | 0.703 | 0.688 | 0.918 |
| AI surrogate | 0.55 | 0.898 | 0.898 | 0.957 |
| AI surrogate | 0.60 | 0.823 | 0.808 | 0.918 |
| AI surrogate | 0.65 | 0.764 | 0.763 | 0.883 |

At a=0.80, median node balanced accuracy remains approximately 0.81 in all three domains, while boundary F1 is 0.220 (lattice), 0.469 (SBM), and 0.642 (AI surrogate).

## Interpretation
1. Node classification can remain reasonably accurate while edge-boundary reconstruction degrades much more strongly. A small number of incorrectly classified nodes can alter several incident edges, so edge F1 is sensitive to local label errors and graph degree.
2. Supervised threshold calibration on separate training seeds does not materially move the first sampled F1<0.80 point. It gives small, domain-dependent gains and sometimes makes held-out performance worse. It is not a robust repair.
3. The transition near a=0.50 is partly built into the benchmark: states are encoded at ±0.5 and noise is bounded by a. For a≤0.50, sign labels cannot flip (apart from measure-zero endpoints); for a>0.50, flips become possible. These are properties of this encoding plus graph topology, not intrinsic physical constants or universal Ω thresholds.
4. Graph structures and degree distributions differ, so the domain scores are not a clean ranking of real physical, informational or AI systems.

## Evidence limits
All substrates are synthetic; the lattice is not a calibrated material field and the AI graph is not a deployed model. Labels are directly encoded into node values, so this is a robustness test of a known partition, not latent-state discovery. Calibration is supervised and optimistic, not an unsupervised deployment procedure. Only independent uniform bounded noise is tested; correlated, structured, adversarial and sensor noise remain untested. The noise grid spacing is 0.05; reported failure points are sampled values, not exact critical thresholds.

## Decision
The simple threshold adjustment does not solve the robustness problem. The narrower supported conclusion is: **boundary quality needs its own reliability metric; node-state accuracy alone is insufficient.**

## Next test
Test correlated spatial/graph noise and compare graph-aware denoising against the raw threshold extractor, freezing preprocessing parameters on training data and evaluating on the same held-out seeds. Include a null model that preserves node error rate while randomizing error placement to separate topology effects from clustered errors.
