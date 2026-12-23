# OMEGA-LIGHT-TEMPORAL-ADAPTIVE-REWIRING-014

Date: 2026-12-23  
Status: executed in Python; source, tests, and results committed and read back.

## Question
Does rewiring based on temporal relationships between nodes preserve the final spatial intensity state better than instantaneous adaptation or random rewiring?

## Model and protocol
- 2D periodic 8×8 lattice: 64 nodes, 128 undirected edges, degree 4.
- Focusing DNLS toy model: coupling C=1, nonlinearity γ=0.25, RK4, dt=0.01.
- Initial state: two smooth intensity peaks plus weak phase noise.
- 300 formation steps, then 60 steps of history collection.
- Six adaptation rounds; four accepted degree-preserving double-edge swaps per round, followed by 50 evolution steps.
- Eight seeds; five conditions: fixed topology, random rewiring, instantaneous-intensity adaptation, temporal adaptation, and anti-temporal negative control.
- Each rewired condition performs exactly 24 accepted swaps. Edge count and degree sequence remain unchanged.
- Temporal decisions use only the preceding 51 intensity snapshots. No future trajectory data enters the decision.

## Results
Metric: Pearson correlation between final site-intensity vector and fixed-topology reference for the same seed. Higher means greater similarity to that reference, not a universal stability score.

| Condition | Mean correlation | SD |
|---|---:|---:|
| Fixed topology | 1.000 | 0.000 |
| Random rewiring | 0.259 | 0.177 |
| Instantaneous adaptation | 0.484 | 0.189 |
| Temporal adaptation | 0.392 | 0.272 |
| Anti-temporal control | 0.125 | 0.111 |

Paired seed-level bootstrap differences versus random rewiring:
- Temporal minus random: +0.133; 95% interval [-0.078, +0.336]; positive in 5/8 seeds.
- Instantaneous minus random: +0.225; interval [-0.011, +0.435]; positive in 7/8 seeds.
- Anti-temporal minus random: -0.134; interval [-0.284, +0.010]; positive in 3/8 seeds.

Maximum relative norm drift across 40 runs: 3.70×10⁻⁸. All rewired runs completed exactly 24 accepted swaps and preserved the degree sequence.

## Interpretation
Temporal adaptation exceeded random rewiring on average in this run, but uncertainty is large and the paired bootstrap interval includes zero. It did not outperform the simpler instantaneous rule (0.392 versus 0.484). The anti-temporal control had the lowest mean similarity, directionally consistent with the selected temporal metric mattering, but its interval versus random also includes zero.

This does **not** establish that temporal relationships provide a reliable advantage. The tested history-aware criterion is promising relative to random on average, but weaker than instantaneous adaptation under this objective. The adaptation objective (co-fluctuation of intensity increments) and outcome metric (final-state similarity) are not identical.

## Limitations and next test
- Only eight seeds; intervals are broad.
- Candidate swaps are sampled (600 proposals per decision), not exhaustively optimized.
- Temporal correlation uses intensity increments, not complex phase coherence or multi-window stability.
- The fixed-topology reference is a trajectory control, not an empirical physical reference.
- This is a mathematical DNLS network experiment, not evidence about vacuum, photons, or real-space topology.

Next: increase the seed count and test alternate history windows; compare the adaptation objective with a directly predictive measure of future state divergence using strictly held-out evaluation.
