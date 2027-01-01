# Ω-FIELD v1.4 — Observation ledger / fact–hypothesis separation

Date: 2027-01-02

## Purpose

v1.4 establishes a strict boundary between detector observations and interpretations.
It does not attempt to prove physical identity. It prevents an association score,
missing detection, or model expectation from being written as a fact about reality.

## Rules

1. `OBSERVED` means only that the detector reported an observation.
2. `NOT_OBSERVED_IN_CURRENT_FRAME` means only that no corresponding detection is present in that frame.
3. A missing detection does not establish physical disappearance.
4. Candidate links are ranked descriptive hypotheses, not identity verdicts.
5. The original observation ledger is immutable in meaning; later interpretations are separate records.
6. A physical origin, continuity, split, merge, birth, or death claim requires independent evidence and an explicit operational definition.

## Implemented

- Immutable `Observation` and `Event` records.
- Append-only observation ledger builder with frame and ID validation.
- Candidate-link ranking using position and optional mass/width differences.
- Explicit `HYPOTHESIS_ONLY` status and `physical_identity_claim: false`.
- Frame report distinguishing absence of detection from physical disappearance.
- Self-tests for ledger creation, absence semantics, hypothesis-only links, and duplicate ID rejection.

## Validation

Local self-test result:

```json
{
  "ledger_events": 2,
  "absence_is_not_disappearance": true,
  "candidate_link_is_not_identity": true,
  "duplicate_ids_rejected": true
}
```

All four assertions passed.

## Limitations

- This is a semantic and data-model foundation, not a complete tracker.
- Candidate distances are descriptive quantities, not probabilities and not physical laws.
- No NLS field data, detector uncertainty model, or physical identity benchmark is validated here.
- No automatic birth/death/split/merge inference is made.

## Decision

Adopt fact–hypothesis separation as the v1.4 baseline. Do not allow an association cost
to modify the observation ledger or declare an entity physically absent. Future versions
may add hypotheses and actions, but must preserve this boundary.
