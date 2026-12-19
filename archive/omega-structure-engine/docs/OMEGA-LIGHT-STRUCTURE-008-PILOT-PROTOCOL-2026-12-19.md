# OMEGA-LIGHT-STRUCTURE-008 — Pilot Protocol

**Status:** exploratory controlled comparison, documented after exploratory execution; not preregistered.  
**Date:** 2026-12-19

## Question
Does a prescribed light-like phase drive change network organization beyond spontaneous link accumulation?

## Competing expectations
- H0: after controlling the adaptive-link and group-memory rules, the driven runs do not show a reproducible shift in topology or centralization relative to no-drive runs.
- H1: the drive changes at least one structural measure (edge count, component-size distribution, degree centralization, degree entropy, or edge turnover) beyond the no-drive baseline.
- This pilot does not establish a physical light-matter mechanism.

## Model and fixed parameters
- Eight classical phase oscillators; initially no edges.
- Symmetric adaptive weights, clipped to [0,1].
- Per-node total-weight budget: 1.5.
- Phase coupling K=2.0.
- Link learning rate 1.2; decay 0.35; coherence threshold 0.45.
- Emergent connected-component memory feeds back into pairwise link learning.
- Group-memory rate 0.8; decay 0.18; feedback gain 1.0.
- Edge reporting threshold 0.25.
- dt=0.02; total duration 60; drive active only before t=30.
- Five fixed random seeds: 0–4.

## Conditions
1. No external drive.
2. Drive with chirp 0.
3. Drive with chirp 1.
4. Drive with chirp 3.
5. Drive with chirp 6.

The same Gaussian amplitude envelope (center 15, sigma 6) is used in driven conditions. Chirp changes the temporal phase profile. This is not a photon-resolved or energy-conserving optical model.

## Measurements
- Number of thresholded edges.
- Connected-component sizes and largest-component fraction.
- Degree vector, hub identities, maximum degree.
- Normalized Freeman degree centralization.
- Normalized degree entropy.
- Edge turnover between sampled times.
- Group-memory mean and phase order parameter.

## Controls and reproducibility
- Same seed list across all conditions.
- Paired no-drive versus chirp-3 comparisons are computed from the same seed-specific runs.
- Unit tests cover empty initial graph, symmetric bounded weights and node budget, component thresholding, hub detection, drive influence on phase derivative, and condition coverage.

## Limitations
Eight nodes and five seeds are exploratory. The link-learning and group-memory laws are stipulated. Connected components depend on a threshold. The imposed drive is only a phase forcing term; it does not represent physical photons, spectral energy transfer, or a measured material response.
