# OMEGA-LIGHT-CAUSAL-EDGE-UTILITY-019
Date: 2026-12-23. Executed in Python: 288 primary single-edge interventions plus 432 duration-sensitivity interventions.

## Question
Does an edge that appears dynamically predictive also have greater causal influence when removed? Does restoring that edge restore the prior trajectory?

## Protocol
- 2D periodic 8×8 focusing DNLS toy network: 64 nodes, 128 edges, degree 4.
- Coupling C=1, nonlinearity γ=0.25, RK4, dt=0.01; 12 independent initial states.
- 300 formation steps; 101 snapshots used to score edge relationships.
- Score = 0.5 positive symmetrized lag-one predictive association + 0.5 positive correlation of intensity increments.
- Per seed: 8 low-score edges, 8 high-score edges, and 8 random edges.
- Remove one edge; evolve 30 steps; restore that exact edge; evolve 30 more steps.
- Compare with intact topology at matched elapsed time.
- Duration sensitivity: 6 edges per group and seed at 10 and 60 steps.
- Recovery does not receive an original-graph blueprint; the test is a single-edge ablation/restoration, not network reconstruction.

## Primary results (96 interventions per group)
| Edge group | Mean causal damage | SD | Residual after restoring edge |
|---|---:|---:|---:|
| Low predictive utility | 0.001575 | 0.001114 | 0.005223 |
| Random | 0.001720 | 0.002122 | 0.005885 |
| High predictive utility | 0.003459 | 0.003731 | 0.013596 |

Paired bootstrap over 12 seed-level means, 20,000 resamples:
- High minus random causal damage: +0.001740; 95% interval [+0.000751,+0.002597]; positive in 10/12 seeds.
- High minus low causal damage: +0.001885; interval [+0.001048,+0.002654]; positive in 10/12 seeds.
- Random minus low causal damage: +0.000145; interval [-0.000243,+0.000549].
- High minus random post-restore residual: +0.007711; interval [+0.003664,+0.011211].
- High minus low post-restore residual: +0.008373; interval [+0.004961,+0.011515].

## Duration sensitivity
Mean causal damage, low/random/high:
- 10 steps: 0.0000475 / 0.0000473 / 0.0000620.
- 60 steps: 0.009354 / 0.011388 / 0.025153.
At 60 steps, post-restore residual: 0.05217 / 0.04150 / 0.06797.

## Interpretation
The predictive utility score identifies edges whose removal causes greater trajectory divergence than low-score or random edge removal in this DNLS model. The difference is modest after 30 steps and larger after 60 steps. Restoring the edge/topology does not restore the dynamical state: residual divergence remains, particularly after removing high-utility edges.

This supports a narrow causal statement: these high-score relations have greater causal influence on the trajectory under the tested conditions. It does not establish that they are universally beneficial, nor that this mechanism applies to physical space or vacuum.

## Distinction
Causal influence is not the same as positive utility. An influential edge may support the current trajectory; removing it causes divergence. But whether adding an absent edge improves organization requires a separate edge-addition/replacement experiment.

## Integrity and limitations
288 primary + 432 sensitivity interventions. Maximum relative norm drift 3.47×10⁻⁹. One graph size and one nonlinear regime; sampled edges and finite observation windows. The predictive score is observational, while ablation tests causal influence conditional on this model and state. DNLS is a toy model, not empirical evidence about photons or vacuum.

## Decision
**Partial confirmation:** the learned predictive score ranks causal edge influence better than random/low groups in this model. Restoring topology alone does not restore the dynamical state. Next test: edge addition/replacement, pairwise edge interactions, multiple γ values and graph sizes.
