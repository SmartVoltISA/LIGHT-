# OMEGA-SPECTRUM — Coverage registry v1.0
Date: 2026-12-19

## Purpose
This registry defines the initial coverage map for a continuous-frequency electromagnetic-spectrum research programme. It is an inventory, not a claim that any band has been tested.

## Frequency coverage
The JSON file `data/spectrum_registry_v1.json` is the machine-readable source of truth. Frequency intervals are broad conventional labels and may overlap. In particular, microwave is conventionally a subset of radio; terahertz overlaps the high-frequency edge of microwave and low-frequency infrared; X-ray/gamma separation is not universal.

The programme must never interpret band labels as sharp physical boundaries. Use frequency in Hz as the independent coordinate. For a broad scan use logarithmic spacing, then refine around material resonances, absorption edges, thresholds and phase changes.

## Minimum experiment record
Every run must record the required fields listed in the JSON registry. Unknown or inapplicable values must be explicit null / "not_applicable", not silently omitted.

## Energy matching
Do not treat equal incident energy, equal absorbed energy, equal peak intensity, equal photon number and equal spectral magnitude as equivalent. They are separate control conditions and must be reported separately.

## Priority and limits
Initial priorities are methodological, not claims about scientific importance. Radio through ultraviolet are marked high for establishing validated model families and cross-checking the previous optical toy models. X-ray and gamma coverage requires dedicated ionization / inner-shell / nuclear and high-energy interaction models; extrapolating two-level optical models into those bands is invalid.

## Current status
All rows are `not_started`. Prior OMEGA-LIGHT-001–008 results remain limited to their own declared models. OMEGA-LIGHT-STRUCTURE-008 was a chirp-parameter pilot in a classical network forcing model, not a frequency sweep across the electromagnetic spectrum.

## Next gate
Before running a broad scan, implement:
1. schema validation for every run record;
2. logarithmic frequency-grid generator with explicit lower/upper bounds and resolution;
3. per-material model selection, not one universal Hamiltonian;
4. matched-energy control runner;
5. convergence and benchmark tests.
