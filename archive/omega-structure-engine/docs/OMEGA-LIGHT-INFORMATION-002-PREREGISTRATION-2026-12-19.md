# OMEGA-LIGHT-INFORMATION-002 — Preregistration
Date: 2026-12-19
Status: EXECUTED NUMERICAL MODEL; NOT A LABORATORY EXPERIMENT

## Question
Can spectral phase alone change a material response when the spectral intensity and total pulse fluence of a coherent light pulse are held fixed?

## Hypothesis
H1: In a detuned two-level quantum system driven coherently, quadratic spectral-phase shaping will change the final excited-state population even though the spectral magnitude and integrated field intensity are unchanged.

## Null hypothesis
H0: Under the specified model, final excited-state population is invariant to quadratic spectral phase when spectral magnitude and pulse fluence are fixed.

## Model and fixed parameters
- Material: two-level system, initially in its ground state.
- Rotating-frame Hamiltonian: H(t) = [[-Δ/2, Ω*(t)/2], [Ω(t)/2, Δ/2]].
- Detuning: Δ = 0.45 in dimensionless angular-frequency units.
- Field spectrum: A(ω) = exp[-ω²/(2σ²)] exp[i C ω²], σ = 0.8.
- Chirp values: C = 0, 0.5, 1, 2, 4, 8.
- The spectral phase is changed while |A(ω)| is unchanged.
- Time grid: N = 4096, dt = 0.02.
- Pulse normalization: identical integrated |Ω(t)|² for all chirps; peak amplitude of unchirped pulse = 3.
- Dynamics: fourth-order Runge–Kutta integration of the time-dependent Schrödinger equation.

## Metrics
- Final excited-state population.
- Integrated pulse fluence proxy ∫|Ω(t)|²dt.
- Spectral magnitude deviation from unchirped pulse.
- State norm error.

## Controls
- C = 0 transform-limited pulse.
- All shaped pulses have exactly the same spectral magnitude by construction and equal integrated field intensity to numerical precision.
- Norm conservation is monitored.

## Falsification
H1 is not supported if final excited-state populations are equal within numerical tolerance for all chirps, or if apparent differences arise from unequal spectrum magnitude, unequal fluence, or loss of state norm.

## Interpretation boundary
This is a prescribed classical coherent-drive model. It demonstrates phase-sensitive control under stated conditions, not creation of energy. The electromagnetic source is not dynamically modelled, so total source-plus-matter energy balance is not calculated. It does not establish a new Ω law.
