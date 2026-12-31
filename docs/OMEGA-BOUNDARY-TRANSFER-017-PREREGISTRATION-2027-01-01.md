# Ω-BOUNDARY-TRANSFER-017 — preregistration of cross-domain boundary measurement

Status: EXECUTED — preregistered criteria not met
Date: 2027-01-01

## 1. Question

Can one boundary representation and one measurement procedure be transferred across three structurally different data substrates without changing its definition?

This experiment tests transfer of a measurement protocol, not a universal physical law and not equivalence of the underlying mechanisms.

## 2. Operational definition

Given a graph G=(V,E), a scalar state x_v on each node, and a fixed threshold q:
- node label: s_v = 1 if x_v >= q, otherwise 0;
- boundary edge: (u,v) in E where s_u != s_v;
- boundary density: number of boundary edges / |E|;
- active/inactive component counts: connected components of induced subgraphs;
- component sizes and largest-component fraction;
- optional geometric boundary length only when the substrate has a justified embedding and edge lengths.

No raw counts are compared across different graph sizes or degree distributions without normalization.

## 3. Three substrate classes

A. Physical-field substrate
- Scalar phase/order-parameter field on a 2D periodic lattice.
- The lattice adjacency is fixed and known.
- Ground truth is the analytically or numerically defined sign partition.

B. Information-network substrate
- Scalar information/confidence state on a nonuniform graph.
- Edges encode declared information-transfer links.
- Ground truth partition is generated independently of the measurement algorithm.

C. AI-state substrate
- Scalar activation/state values on a small recurrent or feed-forward network graph.
- This is an explicit synthetic AI surrogate, not a claim about internal states of commercial or frontier AI systems.
- Ground truth partition is generated from a known task/state assignment, not inferred from the boundary detector.

## 4. Primary hypothesis H1

The same graph-boundary extractor will recover known partition boundaries in all three substrate classes with comparable normalized quality, provided graph adjacency and node-state semantics are specified before measurement.

Primary metric:
- edge-boundary F1 against known ground-truth boundary edges.

Secondary metrics:
- normalized boundary density;
- active/inactive component counts and largest-component fraction;
- robustness of F1 and boundary density under threshold perturbation and bounded measurement noise.

## 5. Null hypothesis H0

The shared extractor does not transfer reliably: its boundary F1 falls to the shuffled-label baseline or varies materially across substrate classes under matched noise and threshold perturbations.

## 6. Mandatory negative controls

1. Homogeneous control: all node states on one side of q; expected boundary set is empty.
2. Label-shuffle control: preserve the state histogram but randomly permute labels over nodes.
3. Edge-rewiring control: preserve node states while rewiring edges under a declared degree-preserving procedure; separates state partition from graph geometry.
4. Threshold control: evaluate q-Δ, q, q+Δ with Δ fixed before execution.
5. Noise control: add bounded, seeded perturbations to node states; report every seed, not only the median.

## 7. Fair-comparison rules

- Compare normalized scores, not raw boundary counts across different graph sizes.
- Fix node count bands and report graph degree distributions.
- Keep the boundary extraction code identical across all three domains.
- Do not tune q separately after seeing results. If domain semantics require different q, calibrate it on a separate training split and freeze it before the test split.
- Keep the graph generator, state generator and measurement code as separate modules.
- Include raw per-seed outputs and deterministic seeds in the result JSON.
- Separate measurement transfer from dynamical-law transfer. A successful H1 does not show that the three systems self-organize by the same dynamics.

## 8. Decision criteria

H1 receives provisional support only if, in each domain:
- median boundary F1 >= 0.90 on clean cases;
- median boundary F1 >= 0.80 under the preregistered noise level;
- the shared extractor exceeds the label-shuffle baseline by at least 0.25 F1;
- homogeneous controls produce zero boundary edges;
- no domain-specific change to the extractor is required.

Failure in any domain rejects the broad transfer claim for this benchmark. It does not imply that boundary concepts are useless in that domain; it identifies a failed operationalization.

## 9. Explicit non-claims

This benchmark cannot establish:
- that physical, informational and AI boundaries are the same kind of entity;
- that all three domains share one dynamical law;
- that four boundaries or any fixed count is universal;
- that synthetic AI activations represent consciousness, cognition or the internal operation of a deployed model.

## 10. Execution gate

Before running:
1. Implement the three generators and one shared extractor.
2. Unit-test the extractor on hand-constructed graphs with known boundary edges.
3. Freeze seeds, noise amplitude, threshold perturbation, graph sizes and decision criteria.
4. Run clean, noisy and all negative controls.
5. Save code, raw outputs, aggregate JSON and this report update.

The original preregistration criteria are retained above; the execution appendix below records the later run.


## Execution appendix — 2027-01-01

The benchmark was executed with the following implementation values, which were fixed in the executable script before running: 256 nodes per domain; seeds 0–9; threshold q=0; threshold perturbations ±0.1; clean bounded state noise ±0.05; stress noise ±0.65; and five successful degree-preserving edge swaps per original edge.

This appendix records implementation details after execution; it does not alter the original pass/fail criteria above. The measured stress-noise median F1 was 0.344 (physical-field lattice), 0.585 (information SBM), and 0.752 (synthetic AI graph), so all three failed the preregistered ≥0.80 stress-noise criterion. Clean median F1 was 1.0 in all three domains; shuffle separation and homogeneous controls passed in all three.

The benchmark is therefore **not a full pass**. The clean test measures extraction from states that already encode the known labels; it does not test latent-state discovery. Rewiring is diagnostic only because ground truth is recomputed on the rewired graph using the same labels.
