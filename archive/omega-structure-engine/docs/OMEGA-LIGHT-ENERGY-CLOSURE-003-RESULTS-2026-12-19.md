# OMEGA-LIGHT-ENERGY-CLOSURE-003 — results

Date: 2026-12-19

## Result
The closed two-mode Jaynes–Cummings toy model shows a strong phase-dependent material response while the initial total energy is identical across phase settings.

At t=12, the atom excitation probability varied from 0.07924 (φ=3π/2) to 0.63936 (φ=π), a range of 0.56013. The atom's energy gain was balanced by an equal field-energy loss to numerical precision:
- φ=0: ΔE_matter=+0.2987666; ΔE_field=−0.2987666.
- φ=π/2: ΔE_matter=+0.7063257; ΔE_field=−0.7063257.
- φ=π: ΔE_matter=+0.7352661; ΔE_field=−0.7352661.
- φ=3π/2: ΔE_matter=+0.0911220; ΔE_field=−0.0911220.

Initial total energy for every phase was 1.26499655981586 (dimensionless). Total energy is conserved by the time-independent Hermitian Hamiltonian and unitary eigenbasis evolution; numerical drift remained below 1e-10. The interaction-energy expectation at the reporting time was approximately zero for these selected parameters/times.

## Decision
**H1 supported within this toy model.** Relative phase changes the material response even though the initial coherent-state magnitudes, photon-number distributions, and initial mean total energy are unchanged. The response is an energy-routing/exchange effect: the field loses exactly the energy gained by the material.

## What this does and does not show
It shows that phase organization can influence the pathway and amount of energy transferred to matter in a closed quantum model. It does not show that information creates energy. It does not establish a new physical law or prove that all matter behaves this way. The Hamiltonian, rotating-wave approximation, finite mode count and truncation are idealizations.

## Controls
The preregistered test suite includes Hermiticity, phase-invariant initial energy, total-energy conservation, a no-coupling negative control, phase-dependent response, and matter/field energy closure. The test suite is committed but has not been run in GitHub Actions; do not report CI as passed.
