# Ω-LIGHT — Discrete-to-Continuum Wave Test 001

**Date:** 2026-12-23  
**Repository:** `SmartVoltISA/LIGHT-`  
**Branch:** `main`  
**Status:** Preliminary numerical demonstration; not a physical validation.

## Research question

Can a system made of separate elements exhibit behaviour that is accurately described by a continuous model when observed at scales large compared with the element spacing?

## Hypothesis

For a nearest-neighbour discrete lattice, disturbances whose characteristic width is large relative to the lattice spacing will be described increasingly well by the continuum wave equation.

## Models

### Discrete model

A one-dimensional periodic chain of (N=4096) sites with spacing (a=L/N), where (L=200). The linear nearest-neighbour wave equation has dispersion relation

`omega_d(k) = (2c/a) |sin(ka/2)|`.

### Continuum comparison

The continuum wave equation has dispersion relation

`omega_c(k) = c |k|`.

Both models use the same periodic Gaussian initial displacement and zero initial velocity. Each Fourier mode is evolved analytically to the same comparison time, (t=20).

## Results

| Initial width (lattice spacings) | Relative L2 error | Peak amplitude error |
|---:|---:|---:|
| 2 | 84.023886% | 35.866421% |
| 4 | 30.816180% | 8.151799% |
| 8 | 4.543248% | 0.218114% |
| 16 | 0.570411% | 0.005213% |
| 32 | 0.071315% | 0.002156% |

The relative L2 error decreases monotonically across the tested widths. At width 32a, the profile discrepancy is approximately 0.0713%.

## What this establishes

Within this mathematical toy model, a discrete nearest-neighbour system has a long-wavelength regime that is accurately represented by a continuum wave equation.

This is a concrete example of a change of representation across scale:
- microscopic description: separate sites and local couplings;
- macroscopic description: a smooth field and continuum wave equation.

## What this does not establish

- It does not show that physical space, matter, or the vacuum are fundamentally discrete.
- It does not demonstrate that matter or stable entities emerge from a discrete substrate.
- It does not test light as a universal ontological principle.
- It does not test nonlinear self-organization, particle formation, or transitions between discrete and continuous regimes in nature.
- The agreement is expected from the long-wavelength limit of the chosen lattice model; it is not independent evidence for the model's physical truth.

## Reproducibility

Source: `experiments/discrete_to_continuum_wave_001.py`  
Tests: `tests/test_discrete_to_continuum_wave_001.py`  
Machine-readable measurements: `experiments/discrete_to_continuum_wave_001_results.json`

Run:

```bash
python experiments/discrete_to_continuum_wave_001.py
python -m unittest discover -s tests
```

## Next experiment

Move beyond a fixed linear lattice. Compare:
1. a discrete network with state-dependent or nonlinear local interactions;
2. a continuum model derived independently rather than selected as the known long-wavelength limit;
3. a randomized negative control with matched node count and degree distribution.

Measure structure formation, propagation, stability under perturbation, and whether any continuum description emerges without being imposed.

**Decision:** retain the result as a successful numerical demonstration of discrete-to-continuum approximation, and do not promote it to a claim about the fundamental structure of reality.
