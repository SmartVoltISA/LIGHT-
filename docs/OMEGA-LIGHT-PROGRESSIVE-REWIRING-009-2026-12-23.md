# Ω-LIGHT-009 — Progressive degree-preserving rewiring

Date: 2026-12-23. Numerical run completed.

## Question
How does increasing topological rearrangement affect the later intensity pattern when every node retains its original degree and the graph retains its edge count?

## Protocol
- 2D periodic 8×8 nearest-neighbour lattice: 64 nodes, 128 undirected edges, degree 4.
- DNLS toy dynamics, focusing coefficient γ=0.25, coupling 1, RK4 with dt=0.01.
- Formation: 500 steps; rewired topology: 300 steps; restored original topology: 300 steps.
- Six independent seeds.
- For each seed, one cumulative sequence of valid double-edge swaps is generated. Snapshots are taken at 0, 1, 2, 4, 8, 16, 32, 64 and 128 accepted swaps.
- Every accepted swap preserves the exact degree of every node and the total of 128 edges.
- Recovered intensity is compared with an intact-topology reference evolved for the same post-formation duration.

## Results

| Accepted swaps | Mean intensity correlation | SD | Mean PR | Mean λ₂ |
|---:|---:|---:|---:|---:|
| 0 | 1.000 | 0.000 | 63.97 | 0.586 |
| 1 | 0.888 | 0.043 | 63.97 | 0.562 |
| 2 | 0.789 | 0.076 | 63.97 | 0.543 |
| 4 | 0.601 | 0.153 | 63.96 | 0.541 |
| 8 | 0.254 | 0.087 | 63.97 | 0.564 |
| 16 | 0.034 | 0.069 | 63.97 | 0.573 |
| 32 | -0.044 | 0.163 | 63.97 | 0.686 |
| 64 | -0.043 | 0.195 | 63.97 | 0.729 |
| 128 | 0.078 | 0.053 | 63.96 | 0.756 |

Maximum relative norm drift during recovery: 2.45×10⁻⁸. All 54 calculations preserved edge count and degree sequence. The zero-swap sham control has correlation 1.0.

## Interpretation
Correlation falls strongly with the first several rewiring increments: 1.000 at zero swaps, 0.888 after one, 0.601 after four, and 0.034 after sixteen. At 32–128 swaps the mean remains near zero; the slight rebound at 128 swaps is not evidence of recovery and should be treated as finite-seed variation.

The mean algebraic connectivity increases at larger rewiring levels, while similarity to the reference state remains low. Thus a higher global connectivity measure does not imply recovery of the detailed spatial state. PR changes very little, so this is primarily a loss of the particular intensity arrangement, not a large change in localization.

## Limits
Six seeds and one graph family are exploratory. The experiment uses one nonlinear coefficient, one initial-state family and finite time windows. Correlation measures similarity to one reference trajectory, not a universal quantity called structural integrity. This DNLS graph model is not a physical-vacuum or real-light experiment.

## Conclusion
In this model, the original node degrees and edge count are insufficient to preserve the original intensity trajectory after rewiring. The sharp decline occurs between 4 and 16 accepted swaps in this particular setup; this is not yet a universal critical threshold. Next, test whether the effect persists across graph families, nonlinear strengths, longer recovery windows and statistical rather than pointwise observables.
