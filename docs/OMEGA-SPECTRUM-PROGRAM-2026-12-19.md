# OMEGA-SPECTRUM — Full-spectrum research programme
Date: 2026-12-19
Status: PROGRAM SPECIFICATION — NOT A COMPLETED SPECTRUM SURVEY

## 1. Research question
How do frequency, spectral composition, phase, polarization, coherence, temporal structure and delivered energy affect the state and organization of matter? Under what conditions do these variables change local excitation, energy transfer, correlations, connectivity, mesoscopic groups and persistent structural centres?

The programme does not assume that light creates energy or that one mechanism applies to all matter. Energy conservation is mandatory in every closed-system model.

## 2. Scope: electromagnetic spectrum
Coverage must span the electromagnetic spectrum continuously in frequency, not just a few named bands:
- radio frequency;
- microwave;
- terahertz / far infrared;
- infrared;
- visible;
- ultraviolet;
- X-ray;
- gamma-ray.

Band labels are organizational conveniences, not physical discontinuities. Frequency grids will be logarithmic for broad coverage and refined adaptively near resonances, thresholds, absorption edges and phase transitions. No finite computation can literally test every frequency in a continuum; completeness means declared coverage, explicit resolution, and documented gaps.

## 3. Independent experimental variables
For each field configuration record:
- carrier frequency / full spectral support;
- spectral amplitude and spectral phase;
- bandwidth and spectral density;
- temporal envelope, pulse duration and repetition;
- field amplitude, peak intensity and fluence;
- polarization state;
- coherence time and phase correlations;
- incidence direction / geometry;
- medium, composition, temperature, density, boundary conditions and initial state.

Do not collapse these into a single "light information" scalar.

## 4. Energy controls — never conflate them
Run separate matched-condition comparisons:
A. equal incident total energy / fluence;
B. equal absorbed energy (where measurable/modelled);
C. equal peak field or intensity;
D. equal photon number where a quantized-field comparison makes this meaningful;
E. equal spectral magnitude with changed spectral phase;
F. equal carrier frequency with changed bandwidth / temporal envelope.

These controls answer different questions. Equal incident energy does not imply equal absorbed energy, equal photon number, equal peak intensity or equal microscopic excitation.

For closed quantum models report matter energy, field energy, interaction energy and total energy. The total-energy residual must be bounded and reported.

## 5. Matter models and levels
Do not use one toy model as a universal proxy. Select models by mechanism:
- two-level and multilevel atoms / molecules: resonant transitions and coherent control;
- molecular vibrational / rotational models: infrared and microwave response;
- solids and lattices: phonons, excitons, bands, defects and phase changes;
- plasmas: collective electromagnetic response;
- dielectric / conducting media: polarization, currents, absorption and heating;
- mesoscopic adaptive networks: phenomenological tests of connectivity and organization only.

For each model state what degrees of freedom are included and which are omitted. Classical-drive models are not photon-quantized models. Network simulations are not automatically physical material simulations.

## 6. Response variables
At minimum measure:
1. absorption, transmission, reflection and emission;
2. material-state populations and energy;
3. field–matter energy exchange;
4. spatial and temporal correlations;
5. bond / interaction changes where the model contains them;
6. connectivity, component sizes and degree distribution in network models;
7. centrality and centre identity over time;
8. group formation, splitting, merging and persistence;
9. reversibility after the field is removed;
10. uncertainty, numerical convergence and sensitivity to initial conditions.

A change in graph centrality is not by itself evidence of a physical centre in matter. The mapping from microscopic degrees of freedom to graph nodes and edges must be declared before analysis.

## 7. Experimental design and controls
- Preregister hypothesis, null, model, parameters, observables, exclusion rules and analysis before confirmatory runs.
- Include no-field, sham, noninteracting and suitable domain-specific negative controls.
- Use multiple independent initial states / random seeds and report distributions, not only means.
- Compare against established domain models and known resonances.
- Perform timestep / grid / truncation convergence checks.
- Separate exploratory pilots from confirmatory tests.
- Preserve negative and null results.
- Avoid post-hoc parameter tuning on the same data used for confirmation.

## 8. Analysis strategy
Phase I — inventory: map the spectrum, material classes, interaction mechanisms and available validated models.
Phase II — broad scan: logarithmic frequency sweep with declared energy controls.
Phase III — adaptive refinement: increase resolution around detected response features.
Phase IV — structural response: track correlations, connectivity, centres and persistence only where the material model supports those observables.
Phase V — cross-model comparison: identify what is common and what remains domain-specific.
Phase VI — independent replication and external experimental comparison.

## 9. Decision criteria
A spectral effect is supported only if it:
- exceeds numerical and statistical uncertainty;
- reproduces across independent initial conditions;
- survives appropriate matched-energy controls;
- differs from negative controls;
- is not explained solely by a trivial change in peak intensity, heating or exposure duration unless that is the proposed mechanism;
- has a clear operational definition and measurable prediction.

A universal Ω-level claim requires the same formally defined relation to predict outcomes across materially different domains, and to outperform or add testable predictions beyond established domain-specific explanations. Similar-looking plots are insufficient.

## 10. Current evidence boundary
The archived OMEGA-LIGHT-001–008 work contains small, exploratory models. It does not constitute a full electromagnetic-spectrum survey. Experiments 001–003 study driven two-level / Jaynes–Cummings toy systems; 004–008 study small interacting or adaptive network models. Their findings are limited to their declared assumptions.

The previous OMEGA-LIGHT-STRUCTURE-008 sweep changed a chirp parameter in a classical network forcing model. It did NOT sweep radio through gamma frequencies and must not be described as a spectrum-wide test.

## 11. Next concrete milestone
Create a machine-readable spectrum registry with:
- frequency interval and units;
- material / model class;
- interaction mechanism;
- field representation (classical or quantized);
- matched-energy condition;
- observables;
- validation source / benchmark;
- coverage status and unresolved gaps.

Only after the registry is defined should the first broad scan be implemented.
