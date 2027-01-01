# Ω-FIELD v1.5 — Observation history and relation graph

Date: 2027-01-02

## Purpose

Separate the immutable observation ledger from candidate relations between observations. The system records what the detector reported and does not infer physical disappearance, identity continuity, split, merge, or causality.

## Data model

- Observation node: frame, unique observation ID, measured position, optional mass and width.
- Candidate relation edge: source and target observation IDs, frame gap, relation type, descriptive distance, and component evidence.
- Every edge is marked `HYPOTHESIS_ONLY`.
- Physical identity and causal claims are explicitly false.
- A frame with zero detections remains a zero-detection frame; it is not converted into an entity-death event.

## Prototype test

Synthetic sequence:
- frame 0: two observations;
- frame 1: one observation;
- frame 2: no observations;
- frame 3: two observations.

Results:
- 5 observation nodes;
- 8 candidate temporal-proximity edges;
- gap recorded without a physical-disappearance claim;
- no identity continuity or split/merge asserted;
- duplicate observation IDs rejected.

All self-tests passed.

## Limits

The current relation score is a descriptive distance using position, optional log mass ratio, and optional width difference. Its coefficients and threshold are engineering parameters, not physical laws or calibrated probabilities. Candidate edges are not selected as a single lineage and do not prove ancestry.

This version is a data-architecture prototype, not a validated NLS identity tracker. The next validation step is to test graph behavior under labelled synthetic scenarios and measure false candidate relations, missed relations, and ambiguity retention.
