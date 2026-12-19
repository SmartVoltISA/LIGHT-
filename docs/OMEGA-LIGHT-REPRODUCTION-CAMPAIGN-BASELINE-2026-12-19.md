# OMEGA-LIGHT reproduction campaign — baseline audit
Date: 2026-12-19
Status: source archive integrity verified; numerical re-execution not yet performed in this session.

## 1. Archive integrity
Compared Git blob SHA values between the canonical repository SmartVoltISA/OMEGA-STRUCTURE-ENGINE and the imported archive in SmartVoltISA/LIGHT-.

| Area | Matching files | Result |
|---|---:|---|
| Experiment source and JSON outputs | 16 / 16 | Exact blob SHA match |
| Test files | 8 / 8 | Exact blob SHA match |
| Protocols, results and audit documents | 16 / 16 | Exact blob SHA match |

No source, test, protocol, result or audit file in these checked sets was modified during archiving.

## 2. Experiment inventory and execution gate

| Experiment | Canonical source | Original test | Archived output | Re-execution status |
|---|---|---|---|---|
| INFORMATION-001 | coherent_light_matter_phase_001.py | test_coherent_light_matter_phase_001.py | Results document; no separate JSON | Pending runtime execution |
| INFORMATION-002 | light_information_equal_energy_002.py | test_light_information_equal_energy_002.py | JSON + results document | Pending runtime execution |
| ENERGY-CLOSURE-003 | light_energy_closure_003.py | test_light_energy_closure_003.py | JSON + preregistration + results | Pending runtime execution |
| STRUCTURE-004 | light_structure_004.py | test_light_structure_004.py | JSON + protocol + results | Pending runtime execution |
| STRUCTURE-005 | light_structure_005.py | test_light_structure_005.py | JSON + protocol + results | Pending runtime execution |
| STRUCTURE-006 | light_structure_006.py | test_light_structure_006.py | JSON + protocol + results | Pending runtime execution |
| STRUCTURE-007 | light_structure_007.py | test_light_structure_007.py | JSON + protocol + results | Pending runtime execution |
| STRUCTURE-008 | light_structure_008.py | test_light_structure_008.py | JSON + protocol + results | Pending runtime execution |

## 3. Important reproduction risks found
- Earlier notes for STRUCTURE-008 described an 80-unit horizon in one summary, but the canonical archived source declares T=60. The canonical source takes precedence; this discrepancy must be resolved in the historical narrative, not silently changed in the rerun.
- STRUCTURE-008 is a phenomenological phase-oscillator network with a prescribed drive. It is not an electromagnetic spectrum experiment and does not model photons or field–matter energy closure.
- The previous archive audit explicitly stated that some tests had only been run locally and that GitHub Actions had not run. This status remains unchanged until new execution evidence exists.
- STRUCTURE-004 was previously noted as having archived outputs but no demonstrated fresh independent rerun. Preserve that distinction.

## 4. Required execution environment
The exact runtime and dependency versions must be recovered from each source/protocol and recorded before execution. Do not install floating latest dependencies and call the result exact reproduction. If an old environment cannot be reconstructed, create a separately labelled compatibility rerun and report differences.

## 5. Acceptance criteria
A run is considered reproduced only when:
1. canonical input blob SHAs are recorded;
2. runtime and dependency versions are pinned;
3. original tests pass unchanged;
4. experiment outputs regenerate from the canonical source;
5. archived and regenerated outputs agree within predeclared tolerances;
6. controls and convergence checks pass where specified;
7. raw output, stdout/stderr, command and comparison report are committed.

Until then, status is SOURCE_ARCHIVE_VERIFIED / EXECUTION_PENDING, not REPLICATED.
