# Ω-BOUNDARY-TRANSFER-017 — cross-domain boundary measurement benchmark

Date: 2027-01-01
Status: EXECUTED — overall preregistered criteria not met

## 1. Question and scope

Test whether one unchanged graph-boundary extractor can recover known boundary edges on three structurally different graph substrates:
1. a periodic 2D lattice used as a synthetic physical-field proxy;
2. a stochastic block model used as an information-network proxy;
3. a modular recurrent graph used as a synthetic AI-state proxy.

This is a benchmark of **measurement transfer only**. All three substrates are synthetic. The AI graph is not a deployed model, and the lattice is not a calibrated material simulation.

## 2. Frozen implementation parameters

- 256 nodes per domain.
- Ten deterministic seeds, 0–9.
- Binary reference labels generated independently by each substrate generator.
- Scalar node state: +0.5 for class 1 and −0.5 for class 0, plus bounded uniform perturbation.
- Clean perturbation amplitude: ±0.05.
- Stress perturbation amplitude: ±0.65.
- Primary threshold q=0; sensitivity thresholds q=−0.1 and q=+0.1.
- One shared extractor: classify nodes by threshold, then mark an edge as a boundary exactly when its endpoint labels differ.
- Primary metric: edge-boundary F1 against the known reference boundary edge set.
- Negative controls: homogeneous state, shuffled labels, and degree-preserving edge rewiring.

The numerical values above were set in the executable benchmark before its run. They are documented here as an execution appendix; the original preregistered pass/fail criteria were not changed.

## 3. Graph construction

| Domain | Graph | Nodes | Typical edge count | Reference partition |
|---|---|---:|---:|---|
| Physical-field proxy | 16×16 periodic square lattice | 256 | 512 | Two spatial half-domains |
| Information proxy | Four-block stochastic block model | 256 | 914–1024 | Alternating block labels |
| Synthetic AI proxy | Four modular recurrent blocks with cross-links | 256 | 1798–1811 | Alternating module labels |

The graph degree distributions are not matched. Therefore raw boundary densities are not directly comparable between domains.

## 4. Main results

Median F1 over ten seeds:

| Domain | Clean F1 | Stress-noise F1 | Shuffle-control F1 | Shuffle gap |
|---|---:|---:|---:|---:|
| Physical-field proxy | 1.000 | 0.344 | 0.094 | 0.906 |
| Information-network proxy | 1.000 | 0.585 | 0.271 | 0.729 |
| Synthetic AI-state proxy | 1.000 | 0.752 | 0.454 | 0.546 |

All three domains pass the clean-data criterion (≥0.90), the shuffle-separation criterion (gap ≥0.25), and the homogeneous control (zero predicted boundary edges).

**All three fail the stress-noise criterion** (median F1 ≥0.80). The synthetic AI graph is closest, at 0.752, but still below the threshold. The information graph reaches 0.585; the physical lattice reaches 0.344.

The median F1 under threshold perturbation (−0.1 / 0 / +0.1) was:
- Physical-field proxy: 0.352 / 0.344 / 0.344.
- Information-network proxy: 0.608 / 0.585 / 0.590.
- Synthetic AI-state proxy: 0.755 / 0.752 / 0.755.

Threshold movement by ±0.1 did not restore the stress-noise criterion in any domain.

## 5. Controls and interpretation

### Homogeneous control
All three substrates produced exactly zero boundary edges when every node was placed on the same side of the threshold. All pass.

### Label-shuffle control
Shuffling the node labels while preserving their class counts reduced agreement with the original known boundary edges. All three domains exceeded the preregistered median F1-gap requirement.

### Degree-preserving rewiring
The topology was rewired while preserving node degrees. Ground-truth boundary edges were then recomputed on the rewired graph using the same reference labels. Median boundary density moved toward approximately 0.5 in all three domains.

Important: the rewired extractor F1 is not an independent validation because the reference boundary was recomputed from the same labels on the rewired edge set. It is only an implementation consistency check, not a pass criterion. The meaningful observation is that boundary density depends strongly on graph topology even when node labels are held fixed.

## 6. Decision against the preregistered criteria

| Criterion | Physical | Information | Synthetic AI |
|---|---|---|---|
| Clean median F1 ≥0.90 | PASS | PASS | PASS |
| Stress-noise median F1 ≥0.80 | FAIL | FAIL | FAIL |
| Shuffle gap ≥0.25 | PASS | PASS | PASS |
| Homogeneous control = 0 edges | PASS | PASS | PASS |

**Overall result: FAIL / INCOMPLETE for the preregistered transfer claim.**

The shared extractor works exactly when scalar states preserve the reference labels, but its robustness under the declared stress noise is inadequate. This does not reject the general usefulness of graph boundaries; it rejects the stronger claim that this particular threshold extractor transfers robustly under the tested perturbation level.

## 7. Critical limitation

The clean F1=1.0 result is partly built into the benchmark: the node-state values directly encode the known binary labels as ±0.5, with only ±0.05 perturbation. This tests whether the same code can measure a boundary on different graph structures. It does **not** test whether the system can discover meaningful states from raw physical, informational or AI data.

The stress-noise test is more discriminating, but it is still synthetic and uses a single noise amplitude. The graph generators, class balance and edge densities differ.

## 8. Conclusion

What is supported:
- One graph-boundary extraction algorithm can be applied unchanged to three different synthetic graph classes.
- It recovers the constructed reference boundary perfectly on clean encoded states.
- It rejects homogeneous and shuffled-label controls in the expected way.
- The observed boundary density is sensitive to graph topology.

What is not supported:
- Robust boundary detection under the tested stress noise.
- Transfer to real physical materials, real information systems or deployed AI models.
- A common physical or dynamical law across the three domains.
- Any universal fixed number of boundaries.

## 9. Next experiment

Do not lower the noise amplitude merely to obtain a pass. The next meaningful step is a preregistered noise-response curve across several amplitudes, with a separate calibration split and a held-out test split. Also replace directly encoded labels with independently generated observables or features, so the extractor is tested on state discovery rather than a label already written into the input.

Artifacts:
- experiments/omega_boundary_transfer_017.py
- experiments/results/omega_boundary_transfer_017_results.json
- docs/OMEGA-BOUNDARY-TRANSFER-017-PREREGISTRATION-2027-01-01.md
