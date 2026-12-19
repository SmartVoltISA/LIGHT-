# OMEGA-LIGHT-ENERGY-CLOSURE-003 — preregistration

Date: 2026-12-19

## Question
Can the relative phase between two finite quantum field modes change the material response while the initial total energy and each mode's photon-number distribution remain unchanged, with energy explicitly exchanged between field and matter and conserved by the closed model?

## H1
At fixed coherent-state amplitudes (same magnitude per mode), changing only the relative phase changes the two-level system's excitation dynamics.

## H0
The excitation dynamics are invariant under relative phase changes under the specified Hamiltonian and initial conditions.

## Model
A two-level material system coupled to two quantized bosonic modes using a time-independent two-mode Jaynes–Cummings Hamiltonian (rotating-wave approximation):
H = (ωa/2)σz + ω1 n1 + ω2 n2 + Σj gj(σ+ aj + σ− aj†).

Parameters: ωa=1.15, ω1=1.0, ω2=1.3, g1=g2=0.08 (dimensionless units); Fock truncation N=8 per mode. Atom starts in ground state. Both field modes start in coherent states with |α1|=|α2|=sqrt(0.8); relative phase φ of mode 2 is varied.

## Controls and invariants
- Identical coherent-state magnitudes for all φ, hence identical photon-number distributions and initial mean field energy.
- Initial atom state is identical and unexcited.
- No-coupling control: g1=g2=0 must leave atom unexcited.
- Closed-system energy expectation <H> must remain constant during unitary evolution.
- At each sampled time, report material and field subsystem energy changes; interaction energy is reported separately.

## Metrics
Excited-state probability P_e(t); maximum P_e on t∈[0,100]; time of that maximum; ΔE_matter, ΔE_field, ΔE_interaction; total-energy drift.

## Numerical method
Diagonalize finite Hermitian Hamiltonian and evolve exactly in its eigenbasis. 2001 equally spaced samples on [0,100]. This avoids time-integration drift.

## Scope and limitations
This is a finite-dimensional quantum toy model, not a full Maxwell–matter simulation. The rotating-wave approximation and Fock truncation apply. Dimensionless parameters are illustrative. A phase-dependent response is not a new physical law and does not establish that information creates energy. The model tests phase-sensitive control and energy exchange in a closed Hamiltonian system.
