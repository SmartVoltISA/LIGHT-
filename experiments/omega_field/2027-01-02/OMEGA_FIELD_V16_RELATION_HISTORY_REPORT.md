# Ω-FIELD v1.6 — Temporal relation history

Date: 2027-01-02

## Purpose

Extend v1.5 by retaining a history record for each candidate relation and
detecting one-to-many / many-to-one patterns in the observation graph.

## Semantic boundaries

- Nodes are detector observations, not proven physical entities.
- Edges are temporal-proximity candidates, not identity links.
- One-to-many and many-to-one patterns are graph descriptions only.
- Empty frames are recorded as no detections; they do not prove disappearance.
- No causality, split, merge, or physical identity is inferred.

## Prototype self-test

Synthetic fixture: 5 observation nodes, one empty frame, candidate temporal
edges across a maximum gap of 3 frames.

Results:
- 5 observation nodes retained.
- 8 candidate relation edges generated.
- 8 relation-history records generated.
- 6 graph-pattern candidates detected.
- Empty frame preserved without a physical-disappearance claim.
- Identity and causality claims absent from all candidate edges.
- Duplicate observation IDs rejected.

All assertions passed in the local prototype test.

## Limitations

This is a schema and deterministic fixture test, not a validated physical
tracker. Candidate edges use hand-set position, mass, and width distance
thresholds. The graph can be dense and produce many false candidate relations.
The current relation-history record is a single candidate observation, not
yet a statistically calibrated persistent relation. No NLS detector data or
ground-truth split/merge experiment was used.

## Decision

Keep v1.6 as a relation-history prototype. Do not claim physical split, merge,
identity continuity, or causality. Next tests must measure false-edge rate,
missed-edge rate, graph density, and sensitivity to thresholds on labelled
synthetic data before any physical interpretation.
