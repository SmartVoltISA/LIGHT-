# Ω-Light-02 — Preregistered Experimental Protocol v0.1

**Date:** 2026-12-21  
**Repository:** `SmartVoltISA/LIGHT-`  
**Status:** PROTOCOL DRAFT — NOT EXECUTED  
**Purpose:** Convert the Ω-Light research question into a reproducible, falsifiable comparison. This document defines an experimental implementation, not a claim that the model is physically correct or superior.

---

## 1. Primary question

Under matched graph, initial-state, forcing, and computational budgets, does a system with three distinct horizon entities and an explicitly defined internal-potential/impulse mechanism exhibit reproducible self-initiated activity or structural recovery that is absent or materially weaker in a conventional wave/message control?

The experiment must distinguish:
- persistence caused by residual initial energy;
- activity caused by continuing external forcing;
- internally triggered transitions;
- numerical instability or runaway amplification;
- genuine recovery of organization after perturbation.

## 2. Hypotheses and null hypotheses

**H1 — internal impulse:** After external forcing is switched off, the Ω condition with potential-triggered impulses produces more internally triggered impulses than its no-internal-impulse ablation.

**H0-1:** The internally triggered impulse rate is not greater than the no-internal-impulse control beyond the preregistered uncertainty interval.

**H2 — three-horizon contribution:** The complete H1/H2/H3 condition produces a different and more robust exchange/retention/emission profile than any single-horizon ablation.

**H0-2:** Removing any one horizon does not materially change the preregistered flow and recovery metrics.

**H3 — memory utility:** A memory-enabled condition improves recovery on held-out perturbations compared with an otherwise identical no-memory condition, without exceeding the energy/resource budget.

**H0-3:** Memory does not improve held-out recovery beyond the preregistered minimum effect.

**H4 — multi-band contribution:** Multiple spectral channels change propagation or recovery outcomes relative to a single-band condition when total initial field energy is matched.

**H0-4:** Multi-band and single-band conditions are equivalent within the preregistered equivalence margin.

These are hypotheses to test, not expected outcomes. No hypothesis is accepted from a single seed or a single parameter setting.

## 3. Experimental units and geometry

Run separate spatial configurations:
- 2D square lattice;
- 3D cubic lattice;
- 4D-spatial hypercubic lattice.

Do not call 4D-spatial a 3+1 spacetime model. For each geometry, record node count, edge count, degree distribution, boundary conditions, and graph diameter. Use at least two scales per geometry in the confirmatory campaign; choose exact sizes after a runtime pilot and freeze them before confirmatory runs.

Use identical graph instances for paired control/experimental comparisons. Use periodic boundaries as the primary condition and a separately reported open-boundary sensitivity condition. Do not compare dimensions using raw totals alone; normalize by node count and report both normalized and absolute values.

## 4. State representation

For each node i and band b, maintain a complex field state:

`z[i,b,t] = a[i,b,t] * exp(j * phi[i,b,t])`

Record amplitude, phase, and band identity separately. The seven initial abstract bands are radio, microwave, infrared, visible, ultraviolet, X-ray, and gamma. In this digital experiment, these are channel labels; they do not imply physical electromagnetic frequencies or physical cross-sections.

Each node also has:
- medium state `m[i,t]`;
- stored reservoir `r[i,t] >= 0`;
- memory state `q[i,t]` (only in memory-enabled conditions);
- refractory/cooldown state;
- horizon coupling identifiers where applicable.

The three horizon entities must be represented as separate stateful objects, not merely as three labels assigned to otherwise identical nodes.

## 5. Horizon entities — operational implementation for this experiment

This protocol uses the following candidate digital behaviours. They are experiment-specific operational definitions, not definitions of astrophysical horizons.

**H1 — inward/absorbing**
- accepts incoming field according to a fixed capture coefficient;
- transfers captured magnitude into its reservoir;
- emits only through an explicitly specified leakage/release parameter;
- reports incoming, retained, and released quantities separately.

**H2 — outward/emitting**
- receives an internal reservoir/medium state;
- emits an outgoing field according to a fixed emission rule;
- records the source of every emitted impulse;
- cannot create unbounded energy: emission must debit a defined reservoir or be counted as externally supplied energy.

**H3 — bidirectional/exchange**
- has separately measured inward and outward flux;
- couples its reservoir and the active medium;
- may exchange in both directions during the same run;
- reports net and gross flux separately so that cancellation cannot hide activity.

H1, H2, and H3 each have independent parameters and state. The full model includes all three. Ablations remove one entity and its couplings while keeping the remaining system and total resource accounting explicit.

## 6. Active medium and potential

The active medium is a separately represented state between/among the horizon entities. It is not silently identified with a horizon.

Candidate local potential for node i:

`P_i(t) = sum_{j in N(i)} w_ij * ||u_i(t) - u_j(t)||^2 / (sum_{j in N(i)} w_ij + epsilon)`

where `u_i` is a preregistered vector of normalized medium and field features, `w_ij` are fixed nonnegative coupling weights, and `epsilon` is a fixed numerical stabilizer.

Global potential summary:

`P_global(t) = mean_i(P_i(t))`

This is a structural difference measure, not physical energy. It must not be reported in joules or equated with thermodynamic potential energy.

**Internal impulse rule (candidate v0.1):** An internal impulse is eligible only when `P_i(t)` crosses a fixed threshold from below, the node is not in cooldown, and the local reservoir/medium budget can fund the impulse. Threshold, cooldown, and impulse debit must be fixed before confirmatory runs. A threshold crossing without a funded impulse is recorded as an unmet trigger, not an impulse.

## 7. Wave propagation and accounting

Use one documented discrete propagation rule shared by the control and Ω conditions wherever possible. A candidate linear baseline is:

`z_i(t+1) = (1-delta) z_i(t) + c * sum_j A_ij * (z_j(t) - z_i(t)) + s_i(t)`

where `delta` is damping, `c` is the propagation coefficient, `A` is the normalized adjacency operator, and `s_i(t)` is the explicitly logged source term. Stability bounds must be established in a pilot and frozen before confirmatory execution.

Every source term must be classified as:
1. initial condition;
2. external forcing;
3. internally triggered impulse;
4. horizon emission;
5. boundary/reflection term.

Do not count the same event twice when an internal impulse is subsequently emitted by a horizon.

For every step, log input, output, retained reservoir, dissipated quantity, and numerical residual. If the model is not energy-conserving by construction, describe the tracked quantity as a model budget rather than physical energy. Reject runs with unexplained budget residuals above the preregistered tolerance.

## 8. Candidate Ω operators

The symbols `−`, `+`, `0`, and `T` are not yet universal mathematical operators. For Ω-Light-02, each implementation must be versioned and specified in code before the run:
- `−`: a declared differentiation/separation transform on the selected state representation;
- `+`: a declared integration/assembly transform;
- `0`: a declared boundary/transition decision condition;
- `T`: a declared state or scale transformation with explicit input/output dimensions.

Each operator requires unit tests, invariants, and a minimal example. If an operator cannot be given an unambiguous executable definition, it is excluded from the confirmatory claim and listed as unresolved. Do not retrofit definitions after viewing confirmatory results.

## 9. Conditions

Minimum paired conditions:
- A: conventional wave/message control;
- B: complete Ω candidate;
- B-no-potential: potential calculation disabled;
- B-no-internal-impulse: internal impulse trigger disabled;
- B-no-H1;
- B-no-H2;
- B-no-H3;
- B-no-memory;
- B-single-band;
- B-external-only: no internally generated source after forcing ends.

All paired conditions use the same graph instance, initial state, external forcing schedule, and random seed. Match initial field budget and maximum permitted computational resources. Report any unavoidable mismatch.

## 10. Run schedule and reproducibility

**Pilot stage:** determine stable parameter ranges, test code paths, estimate runtime, and validate accounting. Pilot data are not confirmatory evidence.

**Freeze stage:** publish exact equations, parameter values, seeds, graph-generation rules, stopping rules, software versions, and metric definitions before confirmatory runs.

**Confirmatory stage:** use a minimum of 30 independent seeds per frozen condition, unless a power analysis justifies a larger sample. Paired seeds must be used across conditions. If runtime makes this infeasible, report the deviation before running and do not call the result confirmatory.

Store for every run:
- source commit SHA;
- configuration JSON;
- random seed;
- raw time-series output;
- summary metrics;
- stdout/stderr and failure status;
- runtime and resource use;
- integrity hashes for raw files.

A run that crashes, diverges, or violates accounting is not silently discarded. Record it and classify the failure according to preregistered rules.

## 11. Primary and secondary metrics

**Primary metrics**
1. internally triggered impulses per node per step after external forcing stops;
2. time to last internally triggered impulse after forcing stops;
3. boundedness/stability: fraction of runs that remain within frozen state and budget bounds;
4. recovery score after a standardized perturbation, measured against the pre-perturbation reference state.

**Secondary metrics**
- gross inward and outward horizon flux;
- reservoir retention and release;
- propagation reach and time-to-reach;
- spectral distribution and cross-band transfer;
- spatial and spectral entropy;
- cycle count and cycle persistence;
- structural similarity before/after perturbation;
- memory benefit on held-out perturbations;
- compute time, memory footprint, and communication cost.

Define recovery score before execution. A proposed measure is normalized similarity to the pre-perturbation state at a fixed post-perturbation horizon, with the similarity function and normalization frozen in the config. Do not select the most favourable metric after seeing results.

## 12. Analysis plan

- Compare conditions with paired-seed differences.
- Report mean, median, dispersion, confidence intervals, and full seed-level data.
- Report all dimensions and parameter ranges, including negative and null results.
- Correct for multiple comparisons or clearly label exploratory comparisons.
- Test robustness across the frozen parameter sweep.
- Separate statistical difference from practical effect size.
- Do not infer life, consciousness, or physical truth from persistence, oscillation, or self-initiated digital events.

## 13. Failure criteria

A run fails technical validation if:
- state values become non-finite;
- configured stability bounds are exceeded;
- budget residual exceeds tolerance;
- event provenance is missing or double-counted;
- configuration or source SHA is absent;
- the same seed/configuration cannot be reproduced within declared numerical tolerance.

A model may validly produce no self-initiated impulses. That is a scientific result, not a reason to alter the trigger rule after the fact.

## 14. Current decision and next gate

**Current status:** protocol draft only. No Ω-Light-02 confirmatory run has been executed.

Next gate:
1. implement the smallest 2D prototype with A/B and all event provenance;
2. add unit tests for horizon flows, potential, impulse budget, and propagation;
3. validate accounting and deterministic seed replay;
4. run a pilot and publish the exact configuration;
5. freeze the preregistration;
6. only then start confirmatory runs.

**No performance or emergence claim is authorized until raw runs, source, configs, and analysis are committed and independently reproducible.**
