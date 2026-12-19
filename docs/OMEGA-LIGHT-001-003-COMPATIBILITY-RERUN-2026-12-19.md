# OMEGA-LIGHT-001–003 — independent compatibility rerun
Date: 2026-12-19
Status: PARTIAL RE-RUN PASSED; not yet a full campaign replication

## Environment
- Python runtime: tool-provided Python environment
- NumPy: 2.3.5
- SciPy: 1.17.0
- Canonical source commit/file blob SHAs are listed below.
- The original repository requirements specify numpy>=1.26 and scipy>=1.11 for research scripts. This run used the installed versions above; it is therefore an independent compatibility rerun, not proof of bitwise-identical historical environment.

## Source identity
- INFORMATION-001 `experiments/coherent_light_matter_phase_001.py` — b95559728adf9d2650ec5b472b28ac97dc08a498
- INFORMATION-002 `experiments/light_information_equal_energy_002.py` — 0cd372e68711f4ae4ac9b8fae865b737278ccad8
- ENERGY-CLOSURE-003 `experiments/light_energy_closure_003.py` — 81bffdbcc6dabc78254e6f0e4987bc353d0c9222

## Results
### INFORMATION-001
The canonical pulse-unitary calculation was re-executed. Excited populations for phases [0, π/2, π, 3π/2] were [0.5, 1.0, 0.5, approximately 0]. State norms remained 1 within floating-point precision. Material energy changes were [0, -0.5, 0, +0.5] in the dimensionless model. All three canonical test conditions were independently asserted and passed.

### INFORMATION-002
All six chirp cases were re-executed from the canonical algorithm. Excited populations: 0.814866048490, 0.780126825386, 0.782757288789, 0.956210812303, 0.995520275961, 0.999824828444. Fluence proxy was 19.940105822687055–19.940105822687066. Maximum spectral-magnitude deviation was 2.22e-16. Norm error remained below 8e-10. The four canonical test conditions were independently asserted and passed. Values agree with the archived report to its displayed precision.

### ENERGY-CLOSURE-003
The canonical closed two-mode Jaynes–Cummings calculation was re-executed. Initial total energy was 1.2649965598158674 for all phases. At t=12, matter energy gain and field energy loss cancel to numerical precision for every phase. Maximum total-energy drift was 2.89e-14. The six canonical test conditions were independently asserted and passed.

One small historical discrepancy: the archived report gives the phase-3π/2 maximum excitation probability as 0.6682347860, while this rerun gives 0.6682349270 (difference about 1.41e-7); the time of maximum remains 19.55. The t=12 phase-response and energy-closure values agree to the archived precision. This is logged rather than hidden; a pinned historical numerical environment is still needed to determine whether it is a solver/version rounding difference or a prior output-generation difference.

## Verification boundary
The canonical test predicates were re-expressed as assertions and passed in this Python environment. The original pytest files were not executed unchanged as a repository checkout, and GitHub Actions was not run. Therefore this is a transparent independent compatibility rerun of the algorithms and key assertions, not a claim of full environment-locked replication.

## Next
Repeat STRUCTURE-004–008 in the same way, with particular attention to RK4 stability, sparse linear algebra, controls and the STRUCTURE-008 T=60 source value. Then run the original tests in a reconstructed repository environment and compare all raw outputs.
