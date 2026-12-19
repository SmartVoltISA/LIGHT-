# OMEGA-LIGHT-STRUCTURE-004 — exploratory results (2026-12-19)

## Outcome
H1 is supported within this toy model. Changing only quadratic spectral phase changes final many-body correlations at fixed spectral magnitude and fluence. This was an exploratory sweep; the protocol was documented after the run, not preregistered.

## Model
Three two-level sites (8-dimensional Hilbert space), initially all-ground. Nonuniform site energies, nearest-neighbour XY hopping and density interactions. Prescribed classical complex drive. The graph and couplings remain fixed. dt=0.01, 8192 samples, duration 81.91 dimensionless units.

## Results
| Chirp | Site 0 | Site 1 | Site 2 | Entropy bits |
|---:|---:|---:|---:|---:|
| 0 | 0.262952 | 0.230960 | 0.532959 | 0.905220 |
| 0.5 | 0.616472 | 0.441602 | 0.784820 | 0.690399 |
| 1 | 0.931082 | 0.712161 | 0.863313 | 0.267148 |
| 2 | 0.993158 | 0.893985 | 0.869898 | 0.097840 |
| 4 | 0.992717 | 0.974453 | 0.895467 | 0.043519 |
| 8 | 0.995553 | 0.987241 | 0.803104 | 0.073319 |

All pulses: fluence 13.8472957102. Maximum spectral-magnitude deviation 2.22e-16. State norm error below 2.8e-11. Entanglement entropy shifts by about 0.862 bits between chirps 0 and 4. Pair coherence and connected number correlations also change.

## Negative control
Removing hopping and density interactions leaves the driven state separable to numerical tolerance: entropy below 1e-7 bits and connected number correlations below 1e-7. Local populations still respond to the pulse, but no many-body entanglement is generated.

## Numerical convergence
At dt=0.005, entropy values for chirps 0, 1 and 4 agree with dt=0.01 to the displayed precision.

## Interpretation and limits
Phase-shaped light routes the interacting model into different correlation states under equal fluence and spectral magnitude. This is not physical bond rearrangement: graph topology and couplings are fixed. No atom positions, chemistry, material phase transition, or full field-plus-matter energy balance are simulated. It does not establish information-created energy or a universal Ω law. Next: quantized finite field reservoir, larger lattice, preregistered confirmatory sweep.
