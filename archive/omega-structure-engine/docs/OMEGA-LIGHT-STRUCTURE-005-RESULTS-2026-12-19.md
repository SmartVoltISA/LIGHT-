# OMEGA-LIGHT-STRUCTURE-005 — eight-site pilot results

Date: 2026-12-19

## Status and question
Exploratory pilot, not preregistered. The system was increased from three to eight interacting two-level elements (Hilbert dimension 256). The question was whether spectral-phase control changes collective correlations, whether they persist after the field is removed, and whether a second pulse can reduce them.

## Model
Open eight-site spin-1/2 chain; site energies [0, 0.11, 0.23, 0.07, 0.19, 0.04, 0.16, 0.09]; nearest-neighbour XY hopping 0.16; density interaction 0.08; Gaussian spectral magnitude sigma=0.8; chirps 0, 1, 3, 6; dt=0.02; 2048 samples. The prescribed complex drive acts identically on all sites. Fluence is 1.96 for every chirp.

## Phase sweep
| Chirp | Peak field | Connected-correlation L1 | Half-chain entropy (bits) |
|---:|---:|---:|---:|
| 0 | 0.940558 | 0.228105 | 0.811514 |
| 1 | 0.737990 | 0.269874 | 0.974248 |
| 3 | 0.472167 | 0.384488 | 1.292937 |
| 6 | 0.338053 | 0.473183 | 1.696038 |

The spectral magnitude deviation across pulses was zero at reported precision. Norm errors were below 1e-8. The peak field changes substantially with chirp, so equal fluence is not equivalent to equal peak amplitude or equal temporal envelope.

## Persistence after the drive
After the chirp-6 pulse, the system was allowed to evolve freely under its fixed interacting Hamiltonian for 20 dimensionless time units, sampled at 21 points. Correlation L1 varied from 0.330900 to 0.508341; half-chain entropy varied from 1.696038 to 2.432122 bits. Correlations did not disappear when the drive was removed, but they fluctuated. This is persistence of a correlated quantum state under closed-system dynamics, not evidence of a stable attractor or stationary self-organized structure.

## Formation/reduction test
A second chirp-0 pulse was applied after the free-evolution interval. The correlation L1 increased from 0.338457 to 0.456140; half-chain entropy increased from 2.395714 to 2.813527 bits. The tested second pulse therefore did **not** reduce the selected structural metrics. This is a negative result for the assumed reduction direction and must remain recorded as such.

## Negative control
Removing hopping and density interactions left entropy at approximately 1.14e-9 bits and connected-correlation L1 at approximately 1.53e-8, while the state norm remained approximately one. The collective correlations in this model therefore depend on interactions.

## Decision
H1 is supported at the model level: spectral phase changes collective correlations in an eight-element interacting chain at equal fluence and spectral magnitude. The post-drive state remains correlated but fluctuates. The attempted second-pulse reduction failed. No stable plateau, irreversible destruction mechanism, physical bond rearrangement, energy creation, or universal Ω law has been demonstrated.

## Limitations
- Exploratory sweep, not preregistered.
- Prescribed classical drive; the field source is not dynamically modelled.
- Different chirps produce different peak fields and pulse envelopes.
- Finite closed chain; no decoherence, thermal bath, material positions, or changing bond topology.
- One initial state and one parameter set; broader robustness testing remains necessary.
