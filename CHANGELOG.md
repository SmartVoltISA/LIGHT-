## 2027-01-01 — Ω-BOUNDARY-TRANSFER-019 matched-rate error topology

- Compared random and graph-connected clustered label errors at exactly matched node error counts across three synthetic graph domains.
- Tested 50 seeds per domain and node error rates from 1% to 20%; all 3,000 generated clustered error sets passed a connectivity check.
- Clustered errors retained higher boundary F1 at every tested rate. At 10% errors, median F1 gains were +0.258 (lattice), +0.036 (information SBM), and +0.014 (synthetic AI graph), with node accuracy held equal.
- Recorded topology-dependent error sensitivity; this is a synthetic measurement result, not a universal physical law.
- See `docs/OMEGA-BOUNDARY-TRANSFER-019-RESULTS-2027-01-01.md`.

## 2027-01-01 — Ω-BOUNDARY-TRANSFER-018 held-out noise-response pilot

- Added a three-domain synthetic graph benchmark with 30 training seeds and 50 independent held-out test seeds per domain.
- Swept independent bounded node noise from 0.00 to 0.80 and compared fixed q=0 with a supervised threshold selected only on training seeds.
- First sampled held-out noise amplitudes below median boundary F1=0.80: 0.55 (lattice), 0.60 (information SBM), 0.65 (synthetic AI graph).
- Calibration did not materially move the failure points and sometimes reduced held-out F1.
- Recorded the benchmark-specific ±0.5 encoding margin and the distinction between node balanced accuracy and edge-boundary F1.
- This is an exploratory, non-preregistered synthetic pilot; no physical or deployed-AI inference is made.
- See `docs/OMEGA-BOUNDARY-TRANSFER-018-RESULTS-2027-01-01.md`.

## 2027-01-01 — Ω-BOUNDARY-TRANSFER-018

- Added an exploratory held-out noise-response benchmark with 30 training and 50 test seeds per synthetic domain.
- Swept bounded node-state noise from 0.00 to 0.80; compared fixed q=0 with supervised threshold calibration on separate training seeds.
- First sampled median boundary F1 <0.80: physical lattice 0.55, information SBM 0.60, synthetic AI graph 0.65.
- Found boundary F1 degrades more sharply than node balanced accuracy; threshold calibration did not consistently repair the loss.
- Explicitly labelled the run exploratory and not preregistered; archived code, full JSON and report. No real-world or universal threshold claim.

## 2027-01-01 — Ω-BOUNDARY-TRANSFER-017

- Executed the preregistered graph-boundary measurement-transfer benchmark on three synthetic graph substrates (256 nodes × 10 seeds per domain).
- Rechecked the saved benchmark logic in the working environment; median clean/noisy/shuffle F1 values reproduce the archived result: lattice 1.000/0.344/0.094, information SBM 1.000/0.585/0.271, synthetic AI graph 1.000/0.752/0.454.
- All domains failed the preregistered stress-noise criterion (median F1 ≥0.80); overall result remains NOT PASSED.
- Corrected the preregistration status and removed the obsolete “not executed” registry entry.
- Explicitly retained limitations: synthetic substrates only, labels encoded in clean node states, unmatched graph degree distributions, and rewired F1 is not an independent validation.
- See `docs/OMEGA-BOUNDARY-TRANSFER-017-PREREGISTRATION-2027-01-01.md` and `docs/OMEGA-BOUNDARY-TRANSFER-017-RESULTS-2027-01-01.md`.

## 2026-12-31 — Ω-BOUNDARY-PHASE-007

- Added grid and time-step convergence audit for the synthetic phase-field interface model.
- Four zero crossings persist across stable 201/401/801-point grids; root-position discrepancy decreases with refinement.
- Recorded time-step comparison and an unstable high-resolution/large-step run as a numerical stability failure.
- Explicitly retained the evidence boundary: numerical convergence in an abstract model is not proof of four universal physical entities.

## 2026-12-31 — Ω-BOUNDARY-IDENTITY-005

- Added a field-to-material-response study with three illustrative response mappings.
- Compared boundary-crossing counts across 1–4 sources, time points and thresholds; recorded local gradient passports and noise robustness.
- The four-crossing transition depends on the response mapping and threshold; it is not established as a universal physical count.
- Explicitly classified as a synthetic computational model, not a physical experiment.

## 2026-12-31 — Ω-MULTIBOUNDARY-004

- Added `docs/OMEGA-MULTIBOUNDARY-004-2D-LEVEL-SET-TOPOLOGY-2026-12-31.md`.
- Added `experiments/omega_multiboundary_004.py` and JSON results.
- Tested 2D superlevel-set component splitting, threshold dependence and grid-resolution consistency across six grids.
- Result is explicitly classified as a synthetic scalar-field model, not a full wave-optics simulation.

## 2026-12-31 — Ω-MULTIBOUNDARY-003

- Added `docs/OMEGA-MULTIBOUNDARY-003-NOISE-ROBUSTNESS-2026-12-31.md`.
- Added `experiments/omega_multiboundary_003.py` and JSON results.
- Tested 20 deterministic noise seeds at six noise amplitudes, with raw and 9-point moving-average boundary counts.
- Found strong noise sensitivity in raw threshold crossings; smoothing suppresses some spurious crossings but is not neutral.
- Result is explicitly classified as a synthetic model check, not a physical optical experiment.

## 2026-12-31 — Ω-MULTIBOUNDARY-002

- Added `docs/OMEGA-MULTIBOUNDARY-002-LEVEL-SET-TOPOLOGY-2026-12-31.md`.
- Added `experiments/omega_multiboundary_002.py` and its JSON result file.
- Tested multiple level-set boundaries, a change from two to four crossings, a static control, and grid convergence.
- Classified the result as a synthetic scalar-field model check, not a physical optical experiment.

## 2026-12-31 — Ω-BOUNDARY-001

- Added `docs/OMEGA-BOUNDARY-001-SHADOW-AND-BOUNDARY-DYNAMICS-2026-12-31.md` with the light/shadow distinction, geometric boundary-speed derivation, causal-information limits, independent-fields construction, Ω mapping, test plan and explicit evidence limits.
- Added `experiments/omega_boundary_001.py`, a standard-library analytical model check for geometric projection speed and a moving equality boundary between independently prescribed fields.
- The script is explicitly classified as a mathematical model check, not a physical experiment; no empirical claim is made.
- Recorded the distinction between geometric boundary speed and local photon/information propagation.

# CHANGELOG

## 2026-09-07 — LIGHT v1.0

- Added `experiments/REL-15_memory_inertia_action_test.py`.
- Added `experiments/REL-15_memory_inertia_action_test.md`.
- REL-15 tests the proposed chain from retained history/memory to inertia and action.
- A memoryless first-order response has no post-impulse persistence.
- A second-order retained dynamical state produces inertial persistence with `Δv=J/m`.
- The free-particle action `L=1/2 m v²` gives `p=mv` and constant momentum.
- Result: retained dynamical state supports an inertia mapping, but generic memory does not derive mass.
- Important boundary: the coefficient `m` remains an input of the tested mechanical action; physical mass generation is not derived.
- Updated `LIGHT_HYPOTHESES.md` with H5k.

## 2026-09-07 — LIGHT v0.9

- Added `experiments/REL-14_group_selection_pressure.py`.
- Added `experiments/REL-14_group_selection_pressure.md`.
- REL-14 compares representation/transport structures for R+, U(1)/SO(2), SO(3), and GL(2,R) without selecting U(1) as the target.
- Raw local comparison is representation-dependent across all tested families.
- Compensating transport restores covariance to machine precision for all tested families.
- Transport composition also closes to machine precision.
- SO(3) and GL(2,R) expose non-trivial commutator structure, while R+ and U(1)/SO(2) commute in the tested construction.
- Result: minimal local covariance + transport requirements do not select U(1). This is recorded as an explicit negative selection result.

## 2026-09-07 — LIGHT v0.8

- Added `experiments/REL-13_representation_agnostic_connection_test.py`.
- Added `experiments/REL-13_representation_agnostic_connection_test.md`.
- REL-13 tests local positive-real rescaling, complex phase, and SO(2) rotation without selecting one physical gauge group as the target.
- Raw nearest-neighbour comparison fails covariance for all three representation families.
- A local transport/connection constructed from neighboring representation maps restores covariance to machine precision.
- Result: connection pressure is representation-agnostic across the tested families; this does not select U(1), SO(2), or any physical gauge group.

## 2026-09-07 — LIGHT v0.7

- Added `experiments/REL-12_external_input_audit.md`.
- Added executable `experiments/REL-12_external_input_audit.py`.
- REL-12 audited which parts of the light/QED stack are produced by relation-first structure and which remain external inputs.
- Controlled local-representation test: raw finite differences fail covariance under spatially varying local phase (`~2.36e-2`), while the compensating connection restores covariance to `~2.29e-16`.
- Independent lattice-curvature cross-check remains invariant to `~1.11e-15`.
- Conclusion: connection-like structure is strongly motivated by representation-independent local comparison, but the experiment does not derive U(1).
- Explicit external-input boundary: U(1), spacetime geometry, Maxwell/QED kinetic dynamics, hbar/quantization, bosonic commutators, alpha and matter charge spectrum remain un-derived.

## 2026-09-07 — LIGHT v0.6

- Added `experiments/REL-05_dispersion_kinematics_test.py`.
- Added `experiments/REL-06_polarization_helicity_test.py`.
- Added `experiments/REL-07_energy_momentum_test.py`.
- Added `experiments/REL-08_boundary_fresnel_test.py`.
- Extended `FULL_LIGHT_RUN.md` with quantitative REL-05 to REL-08 results.
- Updated `LIGHT_HYPOTHESES.md` with H5e–H5h.
- REL-05: long-wavelength phase speed approaches `c`; high-k lattice dispersion is explicitly separated from physical photon dispersion.
- REL-06: tested transverse polarization states produce normalized circular handedness `+1/-1`.
- REL-07: plane-wave energy flux and momentum density agree with `S=uc` and `g=u/c` to approximately `6e-13` relative error using frozen CODATA constants.
- REL-08: ideal lossless Fresnel cases preserve `R+T=1`.
- Strict boundary preserved: these tests do not derive U(1), `hbar`, quantization, `alpha`, or spacetime geometry.

## 2026-09-07 — LIGHT v0.5

- Added `LIGHT_PROPERTIES.md` and `FULL_LIGHT_RUN.md`.
- Completed the physical-property inventory and relation-first mapping.
- Added the planned REL-05–REL-11 analysis layer.
- Fixed the scientific boundary: architectural compatibility is not derivation.

## 2026-09-07 — LIGHT v0.4

- Added the discrete U(1) gauge/connection test and recorded H5d.
- Fixed the boundary: U(1) remains an input from established QED, not an Ω derivation.

## 2026-09-07 — LIGHT v0.3

- Added energy relation tests and recorded H5c.

## 2026-09-07 — LIGHT v0.2

- Added QFT_CORE, GAUGE_STRUCTURE, LAGRANGIAN, MINIMAL_STRUCTURE, DERIVATION_CHAIN and LIGHT_HYPOTHESES.

## 2026-09-07 — LIGHT v0.1

- Created the fundamental LIGHT research framework.


## 2026-12-31 — Ω-BOUNDARY-PHASE-008

- Added cross-domain interface comparison report, executable model and JSON results.
- Compared phase-order, density-like, scalar magnetization-like and concentration-like profiles using fixed baseline thresholds.
- Four crossings appeared for two separated domains in all four profiles; single-domain controls yielded two crossings.
- Tested threshold sensitivity and 30-seed Gaussian-noise robustness; raw threshold counts are noise-sensitive.
- Explicitly limited the claim: phenomenological synthetic profiles, not calibrated material simulations; no universal four-boundary law established.


## 2026-12-31 — Ω-BOUNDARY-PHASE-009

- Added dynamical PDE comparison script, JSON results and research report.
- Compared Allen–Cahn-type phase relaxation, Cahn–Hilliard conserved scalar, scalar Landau magnetization proxy, and diffusion-relaxation concentration dynamics.
- Four interfaces persisted at sampled times for two-domain initial states; single-domain controls produced two interfaces.
- Recorded conservation distinction: Cahn–Hilliard mean conserved under periodic boundaries; diffusion-relaxation mean changed.
- Explicitly classified as synthetic PDE computation; magnetic model is not vector LLG and no material calibration is claimed.


## 2026-12-31 — Ω-BOUNDARY-PHASE-010

- Added analytic topology-transition scan, executable NumPy script and JSON results.
- Identified the 2-to-4 crossing transition at critical separation d≈2.640431 for the stated Gaussian profile and threshold.
- Tested domain-amplitude and threshold dependence; a one-domain control gives two crossings.
- Explicitly classified as a level-set topology model, not a dynamic PDE simulation or physical experiment.


## 2026-12-31 — Ω-BOUNDARY-PHASE-011

- Added a reproducible 1-D periodic Allen–Cahn simulation initialized from small correlated random perturbations, without prescribed domains.
- Across 20 seeds, median interface count decreased from 27 initially to 2 by t=5; final outcomes were 0, 2 or 4 interfaces depending on seed.
- Added energy trace, mean-order-parameter trace, parameter sensitivity, exact homogeneous control and stable r=0 control.
- Conclusion limited to spontaneous domain formation and coarsening in this synthetic scalar model; no universal four-boundary law claimed.


## 2026-12-31 — Ω-BOUNDARY-PHASE-012

- Added a 2D spontaneous-domain/coarsening experiment with a periodic scalar Allen–Cahn model.
- Tested 10 deterministic seeds from small random perturbations around an unstable homogeneous state.
- Median interface-edge count decreased from 9,225 to 390 over model time 0–80; discrete free-energy density decreased.
- Added a stable homogeneous control with R=-1, which decayed to numerical zero.
- Recorded periodic-component-label caveat and classified the result as a synthetic scalar-model computation, not a calibrated physical experiment.


## 2026-12-31 — Ω-BOUNDARY-PHASE-013

- Added matched 2D Allen–Cahn / Cahn–Hilliard comparison with five shared random initial conditions.
- Compared interface-edge proxy, model free-energy density and mean conservation.
- At t=10 median edge counts were 450 (Allen–Cahn) and 1316 (Cahn–Hilliard); Cahn–Hilliard mean drift stayed below 5.1e-17.
- Recorded the exploratory scope and limitations: dimensionless PDEs, five seeds, distinct kinetic time scales, no material calibration.


## 2026-12-31 — Ω-BOUNDARY-PHASE-014

- Added spatial-resolution and time-step refinement audit for 2D Allen–Cahn and Cahn–Hilliard.
- Compared 64², 128² and 256² grids with two seeds per grid and a fixed physical noise-correlation length.
- Added length-scaled edge proxy and recorded that spatial convergence is not yet established, especially for Cahn–Hilliard.
- Halving dt at N=64 seed 0 preserved edge counts; explicitly limited this to a local time-step check.
- Recorded exploratory sample size and orientation bias of the Manhattan interface metric.


## 2027-01-01 — Ω-BOUNDARY-PHASE-015

- Added periodic marching-squares contour-length implementation and analytic validation cases.
- Validated circle, rotated ellipse angle sweep, and a circle crossing the periodic seam at four grid resolutions.
- Circle relative perimeter error fell from 0.06119% at 64² to 0.00095% at 512²; ellipse worst-angle error fell from 0.25671% to 0.00381%.
- Explicitly classified as geometric metric validation, not a PDE or physical-material experiment.
- Recorded saddle-cell ambiguity and noisy/percolating contour limitations; next step is application to phase-field trajectories.


## 2027-01-01 — Ω-BOUNDARY-PHASE-016

- Re-ran the exact saved Ω-013 specification and remeasured its periodic phase interfaces using the Ω-015 marching-squares metric.
- Compared marching-squares contour length with edge×dx at three thresholds and eight time samples.
- At t=10, threshold 0 medians: Allen–Cahn 350.89 vs 450 edge proxy; Cahn–Hilliard 1040.19 vs 1316 edge proxy.
- Recorded a configuration mismatch between Ω-013 and Ω-014; the latter is not a direct refinement of the saved Ω-013 run.
- Explicit limitations: five seeds, one grid, dimensionless equations, unresolved component/loop topology and saddle ambiguity.


## 2027-01-01 — Ω-016 execution provenance correction

- Corrected the Ω-016 result provenance: the first JSON had been manually assembled and was not an execution capture.
- Re-executed all ten trajectories (two models, five seeds each, 5000 steps) and replaced the JSON with values aggregated from actual runs.
- Used scipy.fft as the compatible FFT backend for practical execution; equations, parameters, initial seeds and measurement procedure were unchanged.
- Appended an explicit correction to the report. The result remains a dimensionless exploratory remeasurement, not a physical experiment or independent validation.


## 2027-01-01 — Ω-BOUNDARY-PHASE-009–012 static audit

- Audited source code, model equations, initial conditions, controls, periodic-boundary handling and basic explicit-step stability.
- Analytically confirmed Ω-010 critical separation: 2.640431256487184, matching the saved result to rounding.
- Explicitly classified Ω-009, Ω-011 and Ω-012 JSON values as not independently rerun in this audit.
- Recorded why four interfaces are conditional on initialization, threshold, geometry, model and observation time; not a universal result.


## 2027-01-01 — Ω-BOUNDARY-TRANSFER-017 preregistration

- Preregistered a cross-domain benchmark for transfer of one graph-boundary measurement procedure across physical-field, information-network and synthetic AI-state substrates.
- Fixed the primary metric, null hypothesis, negative controls, fairness rules and decision criteria before execution.
- Explicitly limited the claim to measurement transfer; no common physical law or AI cognition claim is implied.
- Status: protocol only; experiment not yet executed.


## 2027-01-01 — Ω-BOUNDARY-TRANSFER-017 executed

- Executed the shared boundary extractor on three synthetic graph classes, 256 nodes × 10 seeds each.
- Clean median F1 was 1.0 in all domains; homogeneous and shuffle controls passed.
- Stress-noise median F1 was 0.344 (physical lattice), 0.585 (information SBM), and 0.752 (synthetic AI graph); all failed the preregistered ≥0.80 criterion.
- Overall transfer claim marked NOT PASSED. No common physical law or transfer to real deployed systems is inferred.
- Added full per-seed result arrays and an explicit limitation that clean states encode the known labels.
