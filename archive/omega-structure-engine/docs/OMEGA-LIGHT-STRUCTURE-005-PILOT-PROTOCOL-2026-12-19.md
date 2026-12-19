# OMEGA-LIGHT-STRUCTURE-005 — pilot protocol

Date: 2026-12-19

**Chronology:** This protocol is written after exploratory runs and is not preregistration.

## Hypotheses
H1: At equal spectral magnitude and fluence, spectral-phase changes alter collective correlations in an eight-site interacting chain.
H0: Changes are within numerical tolerance.

H2 (persistence): Correlation metrics remain nonzero during a post-drive free-evolution interval.
H3 (reduction attempt): A second pulse can reduce a preselected correlation metric. H3 is directional and can fail; it must not be redefined after observing results.

## Model and observables
Open eight-site spin-1/2 chain, dimension 256, nearest-neighbour XY hopping plus density interaction. Observables: all-pairs connected number-correlation L1 and RMS norms; half-chain entanglement entropy; local populations; state norm. Pulse conditions use identical Gaussian spectral magnitude and equal fluence. Peak field and temporal envelope are separately reported.

## Controls
Noninteracting control with hopping and density interaction removed. Free evolution after the first pulse. Second-pulse intervention compared with the pre-pulse state.

## Limitations
This is a finite closed toy model with a prescribed classical drive. It does not simulate a material with moving atoms or changing bonds, and it does not close the energy balance of the field source. A fluctuating nonzero metric is not a stable attractor.
