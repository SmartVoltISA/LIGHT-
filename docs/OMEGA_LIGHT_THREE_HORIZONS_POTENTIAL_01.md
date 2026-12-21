# Ω-Light / Three Horizons / Potential — Research Record 01

**Date:** 2026-12-21  
**Repository:** `SmartVoltISA/SPACE-PRODUCT`  
**Branch:** `experiment/omega-spiral-v1.1-geometry`  
**Status:** CONCEPTUAL MODEL RECORDED / EXPLORATORY SIMULATION PARTIAL / COMPARATIVE CLAIMS NOT VERIFIED  
**Scope:** Record the discussion and current research direction. This document does not alter canonical SPACE or Guardian.

---

## 1. Research question

Can a distributed digital medium be built in which nodes interact through multi-band wave-like impulses, while internal state differences create potential and can initiate further impulses without a new external command?

The research direction is called **Ω-Light**.

The purpose is not to decorate a graph with colours. The purpose is to test whether a wave-field model, three distinct horizon entities, potential, and the Ω operators produce measurable organizational behaviour that differs from a conventional message-passing network.

## 2. Existing Ω operator language

The current conceptual operator set remains:

- **−** — differentiation / separation: from Whole to Different.
- **+** — integration / assembly: from Different to Whole.
- **0** — boundary or transition condition / local decision region.
- **T** — transformation operator changing a state or scale.

These symbols are not yet a complete canonical system of equations. Their operational definitions and measurable quantities must be preregistered before confirmatory experiments.

## 3. Three distinct horizon entities

The user explicitly corrected the earlier two-horizon simplification. The model contains **three separate entities**, each with its own characteristics and dynamics. They must not be collapsed into three labels for one generic node rule.

### H1 — inward / absorbing horizon

- Dominant flow direction: from the surrounding environment inward.
- Functional behaviour to model: capture, intake, retention, accumulation, and boundary-dependent filtering.
- Astrophysical analogy offered: a black hole / accretion system.
- The analogy is structural only. A digital horizon is not a black hole, and the full physics of black holes is not represented by this analogy.

### H2 — outward / emitting horizon

- Dominant flow direction: from the system outward.
- Functional behaviour to model: internal transformation, release, emission, and outward propagation.
- Astrophysical analogy offered: the Sun.
- The Sun is not literally an all-outflow system; it also receives matter and energy. The analogy refers to the dominant outward radiative/particle output.

### H3 — bidirectional / communicating exchange horizon

- Flows occur both inward and outward.
- The system exchanges with its environment and its own interior; flows are connected rather than isolated.
- The target behaviour may include dynamic balance, circulation, and regulation.
- Earth was offered as an analogy for a system with communicating inward and outward flows. It is not claimed to be in perfect equilibrium.

**Important:** H1, H2, and H3 are distinct horizon entities, not merely three randomly assigned node classes. A future implementation must define their geometry, state variables, boundary conditions, and coupling explicitly.

## 4. Potential and impulse

The user identified **potential** as the accumulated difference of states inside a system.

Working distinction:

- **Potential**: an internal condition or capacity for change arising from differences, constraints, gradients, and relations among parts and horizons.
- **Impulse**: a realized event/process that initiates or propagates a state change.
- **Wave/field response**: the subsequent propagation and interaction of the disturbance through the medium.

Potential must not automatically be equated with stored physical energy. For each implementation, its units and operational definition must be specified.

A provisional research sequence is:

```text
state differences / gradients
        ↓
potential formation and redistribution
        ↓
threshold or transition condition
        ↓
internally generated impulse
        ↓
wave propagation and horizon interaction
        ↓
changed organization and new state differences
        ↺
```

The sequence is a hypothesis to test, not a proven universal law. An impulse may be internal or external. It may be damped, absorbed, emitted, transformed, or exchanged.

A provisional abstract notation is:

```
P(t) = Potential(state differences, relations, horizons, constraints)
I(t) = Impulse generated when a defined transition condition is met
S(t+1) = Ω_transition(S(t), P(t), I(t), fields, H1, H2, H3)
```

Do not adopt a derivative such as `I = -dP/dt` as canonical: potential may be redistributed or increase locally while an impulse is generated. A correct relation must be derived and tested.

## 5. Ω-Light: spectral wave medium

The digital medium must not be reduced to white light or RGB.

The design target is a multi-channel representation of the electromagnetic spectrum and wave behaviour:

- radio;
- microwave;
- infrared;
- visible;
- ultraviolet;
- X-ray;
- gamma.

The simulation must distinguish physical electromagnetic quantities from abstract digital channels. These bands have very different physical interactions; assigning computational roles to them is an engineering analogy unless a physical model justifies the mapping.

Per-channel / per-wave variables to consider:

- frequency;
- wavelength;
- amplitude / intensity;
- phase;
- polarization;
- duration / envelope;
- propagation direction;
- attenuation and dispersion;
- coupling / conversion between channels.

Relevant interactions to test include superposition, interference, resonance, attenuation, reflection, absorption, emission, and frequency conversion. Do not assume every interaction applies identically across all spectral bands.

## 6. Dimensional media

The same core rules should be tested in distinct geometries:

- **2D**: two spatial dimensions.
- **3D**: three spatial dimensions.
- **4D-spatial**: four spatial dimensions.

A separate model may use **3+1 spacetime** (three spatial coordinates plus time). This is not the same as four spatial dimensions and must not be conflated with it.

Dimension changes graph connectivity, neighbourhood size, propagation paths, and boundary geometry. Comparisons must control for node count, degree, volume/area, boundary conditions, and total initial energy where possible.

## 7. Living vs non-living mathematics — research framing

The discussion proposed a contrast between:

- a passive / externally driven system that reacts and relaxes;
- an internally active system that accumulates potential, initiates impulses, changes its organization, and may sustain cycles.

This is a research distinction about dynamical organization, not a scientific definition of life. Non-living physical systems can self-organize and sustain oscillations; internal activity alone does not establish life, cognition, or consciousness.

The relevant measurable questions are:

1. Does the system generate impulses after external forcing is removed?
2. Can it maintain bounded, nontrivial dynamics without diverging or simply decaying?
3. Does it preserve or reconstruct organization after perturbation?
4. Does it adapt its internal structure in response to prior outcomes?
5. Does memory improve prediction or recovery on held-out perturbations?
6. Are these effects robust across dimensions and parameter ranges?

## 8. Exploratory simulation actually executed in this conversation

A Python exploratory run was executed with the following setup:

- graph lattices: 2D side 7 (49 nodes); 3D side 4 (64 nodes); 4D-spatial side 4 (256 nodes);
- 8 complex-valued spectral channels;
- 18 propagation steps;
- one initial impulse at a central node;
- 12 random-seed repetitions for each dimension/regime;
- three simplified horizon behaviours: inward absorption/retention, outward emission, bidirectional exchange;
- four population mixes: balanced and three dominant-horizon mixes.

This was a simplified exploratory model, not a faithful implementation of the complete Ω geometry. In particular, the three horizons were assigned as node types, the spectral channels were abstract, the plasma/active medium was not implemented as an independent entity, and the Ω operators −, +, 0, T were not implemented as a full operator system.

The following are the actual mean values returned by that run:

| Dimension | Regime | Mean stored reservoir energy | Mean active nodes at final step |
|---|---|---:|---:|
| 2D | balanced | 0.0865 | 4.0833 |
| 2D | inward dominant | 0.1658 | 1.1667 |
| 2D | outward dominant | 0.0383 | 26.3333 |
| 2D | exchange dominant | 0.0379 | 19.1667 |
| 3D | balanced | 0.0896 | 5.4167 |
| 3D | inward dominant | 0.1545 | 1.3333 |
| 3D | outward dominant | 0.0599 | 22.5833 |
| 3D | exchange dominant | 0.0595 | 13.2500 |
| 4D-spatial | balanced | 0.0550 | 2.4167 |
| 4D-spatial | inward dominant | 0.1237 | 0.8333 |
| 4D-spatial | outward dominant | 0.0233 | 11.1667 |
| 4D-spatial | exchange dominant | 0.0231 | 1.3333 |

Interpretation limited to this implementation: inward-dominant configurations retained more reservoir energy and had fewer active nodes at the final step; outward-dominant configurations had more active nodes in 2D and 3D. The 4D-spatial exchange case had very low final activity. These observations do not establish general properties of the horizons or of Ω.

The first run's script and raw run data were not committed as reproducible benchmark artifacts in this record. They should be reconstructed and saved before treating this exploratory result as a reproducible benchmark.

## 9. Correction: prior comparative figures in the conversation are not verified

The conversation later displayed charts claiming 40 or 100 repeats, recovery times, entropy values, and horizon ablation values. No corresponding executed code, raw data, or saved benchmark was produced for those figures in the available tool trace.

**Those later comparative numbers are withdrawn as evidence and must not be used as verified results.** They may be retained only as unverified conversational claims, not as experiment outcomes.

No verified conclusion currently establishes that Ω outperforms conventional mathematics, or that the simulated system is alive. The comparison needs a reproducible implementation and preregistered metrics.

## 10. Required next experiment: Ω-Light-02

Build two independently implemented systems under matched conditions:

### Control A — conventional wave/message network

- same graph and initial conditions;
- defined wave propagation / message update;
- explicit energy accounting;
- no Ω-specific potential/horizon transition rules.

### Experimental B — Ω model

- three independently represented horizon entities H1/H2/H3;
- explicit inward, outward, and bidirectional flow variables;
- a separately represented active medium between/among horizons, if required by the geometry;
- potential calculated from a preregistered function of internal state differences and relations;
- impulse generation from an explicit transition rule;
- multi-band wave field, not RGB-only;
- 2D, 3D, and 4D-spatial configurations;
- −, +, 0, T implemented as explicit operators with testable definitions;
- memory and feedback introduced as separately controlled factors.

### Required controls

- no-potential control;
- no-internal-impulse control;
- no-H1, no-H2, and no-H3 ablations;
- no-memory control;
- single-band vs multi-band control;
- external forcing vs no external forcing;
- matched energy/resource budget;
- parameter sweeps and multiple random seeds.

### Metrics

- energy/quantity balance and numerical stability;
- impulse count and timing after external forcing stops;
- propagation speed and reach;
- spatial/spectral entropy;
- persistence and boundedness of cycles;
- recovery after perturbation;
- structural retention / reconstruction;
- memory utility on held-out perturbations;
- compute and communication cost.

Before confirmatory runs, preregister hypotheses, null hypotheses, equations, parameters, metrics, stopping rules, and negative controls. Keep raw outputs and exact code with every run.

## 11. Current decision

1. Preserve the three-horizon correction as a foundational Ω research requirement.
2. Preserve potential as a distinct concept from impulse.
3. Build Ω-Light as a full multi-band wave medium, not a white-light or RGB metaphor.
4. Keep 2D, 3D, and 4D-spatial models distinct; distinguish 4D-spatial from 3+1 spacetime.
5. Do not treat the earlier chat-generated comparison charts as evidence.
6. Implement and preregister Ω-Light-02 before claiming superiority or emergence of living behaviour.
7. Keep all work on the experimental branch. Do not modify canonical SPACE/Guardian without a separate verified decision.

**Core research question:** Can internal differences and potential, interacting through three distinct horizons in a multi-band multidimensional wave medium, generate self-initiated impulses and preserve or transform system organization after external forcing is removed?

---

**Record status:** Research direction and limitations documented. Confirmatory experiment not yet run.
