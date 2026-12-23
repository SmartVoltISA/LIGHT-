# OMEGA-LIGHT-STRUCTURE-RECOVERY-016
Date: 2026-12-23  
Status: 60 numerical runs completed in Python; source, tests, results and report saved.

## Question
After disrupting a formed state, does recovery depend on restoring the original topology, leaving the altered topology in place, or applying a local intensity-matching rewiring rule? How sensitive is the state to phase perturbation when topology is unchanged?

## Model and protocol
- 2D periodic 8×8 focusing DNLS network: 64 nodes, 128 undirected edges, degree 4.
- Coupling C=1, nonlinearity γ=0.25, RK4, dt=0.01.
- 12 independent seeds.
- Formation: 300 steps; pre-intervention evolution: 250 steps.
- Intervention: 200 steps; recovery: 400 steps.
- Sham reference runs for the same total elapsed time (850 post-formation steps).
- Topology damage: 12 accepted degree-preserving double-edge swaps.
- Phase damage: random phase rotations on 16/64 nodes, preserving amplitudes at the instant of perturbation.
- Conditions: sham; phase perturbation with fixed topology; topology damage left in place; topology damage followed by restoration of original topology; topology damage followed by 12 intensity-matching adaptive swaps.
- Each graph retains 128 edges and degree 4.

## Results
Primary metric: Pearson correlation of final site-intensity vector against the same-seed sham reference at identical elapsed time. Secondary metrics: spatial autocorrelation similarity and participation ratio (PR).

| Condition | Intensity correlation | Spatial autocorrelation | PR | PR relative error |
|---|---:|---:|---:|---:|
| Sham | 1.000 | 1.000 | 41.42 | 0.000 |
| Phase perturbation, topology fixed | 0.607 | 0.675 | 32.34 | 0.219 |
| Topology damage, persistent | 0.192 | 0.632 | 46.24 | 0.116 |
| Topology damage, then restore | 0.620 | 0.801 | 44.12 | 0.071 |
| Topology damage, adaptive intensity rewiring | 0.163 | 0.515 | 45.59 | 0.102 |

Paired bootstrap (20,000 resamples of 12 seed pairs):
- Restore minus persistent topology: +0.428; 95% interval [+0.303, +0.551]; restore higher in 12/12 seeds.
- Restore minus adaptive rewiring: +0.457; interval [+0.340, +0.564]; restore higher in 12/12 seeds.
- Phase perturbation minus sham: -0.393; interval [-0.446, -0.335].

Numerical integrity:
- 60 completed runs.
- Maximum relative norm drift against matched reference: 1.79×10⁻⁸.
- All runs retained 128 edges and degree 4.

## Interpretation
1. Topology restoration helps recover the reference trajectory. After 12 degree-preserving rewires and an intervention interval, restoring the original graph produces substantially greater final intensity similarity than leaving the rewired graph in place. This is consistent across all 12 seeds.
2. Local intensity-based adaptive rewiring did not reconstruct the original organization. It performed worse than leaving the damaged topology unchanged on the primary metric (0.163 versus 0.192), and substantially worse than explicit topology restoration. This rule optimizes local intensity similarity, not the full historical topology or final reference state.
3. Phase perturbation changes the trajectory even with topology unchanged. The final intensity pattern retains moderate similarity (0.607), but differs reliably from sham. Thus graph topology alone does not specify the complete dynamical state.
4. Structural statistics can disagree. Persistent topology damage has spatial-autocorrelation score 0.632, while adaptive rewiring is 0.515. Neither reproduces the original intensity arrangement. PR alone also does not identify spatial organization.

## What this supports
Within this DNLS toy model: topology and dynamical state are distinct ingredients; restoring topology after damage helps recover the reference pattern but does not guarantee exact recovery; local instantaneous intensity matching is insufficient to reconstruct prior organization; phase perturbations matter even when the graph is unchanged.

## What it does not establish
This does not prove a universal physical law, nor establish that a real vacuum, photon field, or physical space self-repairs by rewiring. Original-graph restoration is externally supplied, not spontaneous recovery. The adaptive rule is only one candidate mechanism.

## Decision and next experiment
Partial support for the Ω relational hypothesis: topology, state and local relations all affect the resulting configuration. This experiment does not demonstrate autonomous recovery. Next, test whether a system with no access to the original graph can recover a stable class of organization using local feedback, memory and multi-scale signals; compare against random rewiring and topology-memory controls.
