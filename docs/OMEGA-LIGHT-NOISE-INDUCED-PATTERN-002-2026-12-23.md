# Ω-LIGHT — Noise-Induced Pattern Formation Test 002

**Date:** 2026-12-23  
**Repository:** `SmartVoltISA/LIGHT-`  
**Branch:** `main`  
**Status:** Executed numerical toy-model experiment; not physical validation.

## 1. Why this follow-up matters

Test 001 began with a localized pulse. That showed persistence/self-trapping but did not establish that a structure could arise without inserting a localized object into the initial condition.

Test 002 removes that localized seed. The initial state is a nearly uniform background with weak, spatially distributed random noise.

## 2. Question and controls

Does focusing nonlinear local interaction amplify small distributed perturbations into a non-uniform spatial pattern?

Use a 1D periodic ring of 256 sites, nearest-neighbour coupling C=1, initial complex amplitude near 1 at every site, and 1% distributed complex Gaussian noise. Compare the linear control γ=0 with γ in {0.25, 0.5, 1, 2, 4, 6}. Six independent random seeds are used for each condition.

The equation and integrator are the same focusing DNLS model and Strang split-step Fourier method used in Test 001. The time step is 0.005 and the run duration is 100.

## 3. Metric

Effective participation is:

`PR_eff = (Σ|ψ_n|²)² / Σ|ψ_n|⁴`.

For a perfectly uniform distribution over 256 sites, PR_eff is 256. A lower value indicates that the norm has become spatially concentrated. Also record the maximum single-site fraction, norm error, and normalized energy drift.

Metrics are averaged over the second half of each run.

## 4. Results

| γ | Mean effective participation | Across-seed SD | Mean maximum site fraction |
|---:|---:|---:|---:|
| 0 | 255.951 | 0.0037 | 0.0041 |
| 0.25 | 55.323 | 5.412 | 0.0518 |
| 0.5 | 59.955 | 2.130 | 0.0368 |
| 1 | 76.869 | 1.210 | 0.0269 |
| 2 | 103.543 | 0.594 | 0.0202 |
| 4 | 134.421 | 0.974 | 0.0154 |
| 6 | 154.598 | 0.715 | 0.0134 |

The linear control remains nearly uniform. At γ=0.25, the effective participation falls from approximately 256 to approximately 55 sites, without a localized initial pulse. The effect appears across all six random seeds.

The norm error remains below approximately 1.7 × 10⁻¹⁰ in the reported scan.

### Time-step sensitivity

For γ=0.25, seed 0, and the same total time, the late effective participation was:
- dt=0.01: 54.623
- dt=0.005: 53.704
- dt=0.0025: 53.851

This is a useful convergence check for the observed pattern metric.

## 5. Interpretation

**Positive result inside the model:** weak distributed noise is amplified into a reproducible non-uniform spatial pattern when the focusing nonlinearity is active. The corresponding linear control remains close to uniform.

The response is non-monotonic: the strongest patterning in this scan occurs around γ=0.25–0.5. Increasing γ further does not monotonically increase spatial concentration. This parameter dependence must be preserved rather than hidden.

This is consistent with modulational-instability/pattern-formation behaviour in the selected nonlinear lattice equation. The nonlinearity is part of the model by construction; the experiment does not derive that law from more primitive principles.

## 6. What this establishes and what it does not

It establishes that:
- a localized seed is not necessary for pattern formation in this DNLS model;
- weak distributed perturbations can grow into a spatially structured state;
- the effect is distinct from the linear control and reproducible across the tested seeds.

It does not establish that:
- the same process occurs in physical vacuum;
- light creates matter or particles;
- the observed pattern is a long-lived stable soliton;
- the DNLS equation is the correct fundamental law of nature.

## 7. Reproduction

Source: `experiments/noise_induced_pattern_formation_002.py`  
Tests: `tests/test_noise_induced_pattern_formation_002.py`  
Results: `experiments/noise_induced_pattern_formation_002_results.json`

```bash
python experiments/noise_induced_pattern_formation_002.py
python -m unittest discover -s tests
```

## 8. Decision and next gate

**Decision:** retain as a positive result for noise-induced pattern formation in a nonlinear discrete model. This is a stronger emergence test than Test 001 because no localized initial object was supplied.

**Next gate:** determine whether the pattern is dynamically persistent or transient. Track individual peaks and correlation length; perturb the evolved pattern; compare recovery against a randomized-phase control; vary lattice size and boundary conditions; and test whether a continuum description can be derived independently.
