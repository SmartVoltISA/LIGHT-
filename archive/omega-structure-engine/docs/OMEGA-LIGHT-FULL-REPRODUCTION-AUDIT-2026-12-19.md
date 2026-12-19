# OMEGA-LIGHT full reproduction audit — 2026-12-19

## Scope
Reproduced the committed experiment implementations for:
- OMEGA-LIGHT-INFORMATION-001
- OMEGA-LIGHT-INFORMATION-002
- OMEGA-LIGHT-ENERGY-CLOSURE-003

The source scripts and corresponding test files were fetched from the repository default branch and their numerical procedures were independently re-executed in a local Python environment. The 13 assertions represented by the three committed test files were evaluated against the reproduced outputs.

## Test summary
**13 / 13 assertions passed locally.**
This is not a GitHub Actions run and must not be represented as CI success.

### 001 — coherent phase control
For pulse area pi/2 and initial coherent superposition:
- phase 0: excited population 0.5; material energy change approximately 0
- phase pi/2: excited population 1.0; material energy change -0.5
- phase pi: excited population 0.5; material energy change approximately 0
- phase 3pi/2: excited population approximately 0; material energy change +0.5
State norm remained 1 within floating-point precision.

Interpretation: phase relative to pre-existing material coherence changes the response. This is a driven two-level toy model, not a quantized field/source model.

### 002 — equal spectral magnitude and fluence
| Chirp | Excited population | Fluence proxy | Peak field |
|---:|---:|---:|---:|
| 0 | 0.8148660485 | 19.9401058227 | 3.000000 |
| 0.5 | 0.7801268254 | 19.9401058227 | 2.753260 |
| 1 | 0.7827572888 | 19.9401058227 | 2.353890 |
| 2 | 0.9562108123 | 19.9401058227 | 1.809601 |
| 4 | 0.9955202760 | 19.9401058227 | 1.313475 |
| 8 | 0.9998248284 | 19.9401058227 | 0.935279 |

Maximum spectral-magnitude deviation from chirp=0: 2.22e-16.
State norm error remained below 8e-10.

Interpretation: spectral phase changes the driven response at equal spectral magnitude and equal integrated intensity in this model. The pulse's temporal shape and peak field do change; this is the control mechanism, not an extra energy source. The source reservoir is not modelled dynamically in 002.

### 003 — closed two-mode Jaynes–Cummings model
At t=12:
| Relative phase | Excitation probability | ΔE matter | ΔE field | ΔE interaction |
|---:|---:|---:|---:|---:|
| 0 | 0.2597970233 | +0.2987665768 | -0.2987665768 | approx 0 |
| pi/2 | 0.6141962503 | +0.7063256878 | -0.7063256878 | approx 0 |
| pi | 0.6393618278 | +0.7352661020 | -0.7352661020 | approx 0 |
| 3pi/2 | 0.0792365550 | +0.0911220382 | -0.0911220382 | approx 0 |

Initial total energy for every phase: 1.2649965598158674 (dimensionless).
Maximum total-energy drift across the 2001-point time sweep and all phases: 2.89e-14.
The no-coupling control leaves the atom in its ground state.
Matter/field energy closure at t=12 holds within 1e-10 for all phases.

Interpretation: phase organization changes the amount of energy transferred from field to matter while the initial total energy is held fixed. This is energy routing/exchange, not energy creation.

## Important audit notes
1. All three sets of committed numerical claims reproduced from the committed source algorithms.
2. 001's phase effect depends on the material's initial coherence and a phase reference; it is not a universal effect of absolute optical phase.
3. 002's field is prescribed classically. Equal fluence does not mean equal temporal waveform; chirp changes pulse duration/peak and temporal ordering.
4. 003 uses a finite two-mode Jaynes–Cummings model, rotating-wave approximation and Fock truncation N=8. It is a controlled toy model, not a full electromagnetic/material calculation.
5. None of these experiments establishes that information creates energy, a new physical law, or a universal Ω mechanism.
6. The source test files were mirrored as 13 local assertions and all passed. GitHub Actions was not triggered; CI status remains unverified.
