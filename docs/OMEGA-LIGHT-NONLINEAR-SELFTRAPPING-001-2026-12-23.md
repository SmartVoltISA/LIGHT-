# Ω-LIGHT — Nonlinear Self-Trapping Test 001

**Date:** 2026-12-23  
**Repository:** `SmartVoltISA/LIGHT-`  
**Branch:** `main`  
**Status:** Executed numerical toy-model experiment; not physical validation.

## 1. Question

Can local nonlinear interaction prevent a localized excitation from dispersing across a discrete network, and does the effect persist under small changes in initial conditions?

## 2. Preregistered comparison

Use a one-dimensional periodic ring with 256 sites and nearest-neighbour coupling (C=1). Start with a unit-norm pulse concentrated at one site. Add a small normalized complex perturbation with amplitude 0.01, using eight independent random seeds.

Compare the linear control (gamma=0) with focusing nonlinearities (gamma=2,4,6,8). Keep the lattice, coupling, initial norm, integration method, time step, and observation time fixed.

The evolution is the discrete nonlinear Schrödinger equation:

`i dψ_n/dt = -C(ψ_(n+1)+ψ_(n-1)) - γ |ψ_n|² ψ_n`.

A Strang split-step Fourier integrator is used with `dt=0.01` through `t=200`.

## 3. Metrics

- Participation ratio: `PR = 1 / Σ|ψ_n|⁴`. Lower values mean the norm is concentrated on fewer sites.
- Maximum site fraction: `max_n |ψ_n|²`. Higher values mean stronger localization.
- Norm error: maximum deviation of `Σ|ψ_n|²` from 1.
- Normalized energy drift: energy range divided by a fixed scale `2C + γ/2`.

The reported participation ratio and maximum site fraction are averaged over the second half of the run. Results are aggregated across eight random seeds.

## 4. Results

| γ | Mean late PR | Across-seed SD | Mean max-site fraction |
|---:|---:|---:|---:|
| 0 | 94.225 | 0.037 | 0.0301 |
| 2 | 139.876 | 0.204 | 0.0177 |
| 4 | 6.080 | 0.021 | 0.3629 |
| 6 | 1.337 | 0.00047 | 0.8638 |
| 8 | 1.150 | 0.00087 | 0.9321 |

Across all runs, maximum norm error was below `8 × 10⁻¹³`. Maximum normalized energy drift was approximately `3.51 × 10⁻⁵`.

A time-step sensitivity check at γ=6 and t=100 gave late PR values of approximately 1.3383, 1.3378, and 1.3377 for dt=0.02, 0.01, and 0.005 respectively. This supports numerical stability of the measured localization metric for this check.

## 5. Interpretation

In this selected DNLS model, stronger focusing nonlinearity produces a clear transition from broad dispersal to persistent localization. At γ=6 and γ=8, most of the norm remains concentrated near one site over the observation window. The effect is reproducible across the eight tested perturbation seeds.

This is evidence for **nonlinear self-trapping within the chosen mathematical model**. It is not evidence that light spontaneously forms particles or stable structures in physical vacuum.

The γ=2 result is more delocalized than the linear control. Therefore, the response is not a simple monotonic improvement with increasing nonlinearity; the regime and parameters matter.

## 6. What this experiment establishes

- A local nonlinear term can qualitatively change propagation on a discrete network.
- A localized excitation can remain localized over a finite observation interval.
- The observed localization is robust to the tested small seeded perturbations.
- Norm conservation and the reported energy drift support numerical integrity for these runs.

## 7. What remains unproven

- Spontaneous formation of localized structures from an initially featureless state.
- Stability over arbitrarily long times or against large perturbations.
- Universality across network topology, dimension, coupling, and initial conditions.
- Any direct correspondence to electromagnetic self-interaction or vacuum physics.
- Whether the same mechanism persists when the nonlinear rule is not inserted by hand.

## 8. Reproduction

Source: `experiments/discrete_nonlinear_selftrapping_001.py`  
Tests: `tests/test_discrete_nonlinear_selftrapping_001.py`  
Machine-readable output: `experiments/discrete_nonlinear_selftrapping_001_results.json`

Run:

```bash
python experiments/discrete_nonlinear_selftrapping_001.py
python -m unittest discover -s tests
```

## 9. Decision and next gate

**Decision:** retain as a positive result for nonlinear self-trapping in a specified discrete model. Do not label it spontaneous structure formation or a physical theory of light.

**Next gate:** remove the imposed localized initial pulse. Start from distributed low-amplitude noise, compare linear and nonlinear conditions, and test whether localized states emerge reproducibly. Add a negative control with phase-randomized or non-focusing nonlinearity, preregister the structure-detection threshold, and repeat across multiple lattice sizes.
