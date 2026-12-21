# Ω-Light-02 — Execution Report 01

**Date:** 2026-12-21  
**Status:** EXECUTED EXPLORATORY CAMPAIGN; NOT A VALIDATED Ω MODEL

## 1. Execution scope

The executable model was run across 2D, 3D and 4D-spatial periodic lattices, two scales per dimension, ten conditions and 30 paired seeds per condition.

- 2D: 5×5 and 7×7 (25 and 49 nodes)
- 3D: 4×4×4 and 5×5×5 (64 and 125 nodes)
- 4D-spatial: 3⁴ and 4⁴ (81 and 256 nodes)
- 7 abstract channels; 64 update steps; one initial externally supplied impulse
- 10 conditions; 30 seeds each
- Baseline executions: **1,800**
- Valid numerical completions: **1,800 / 1,800**
- Divergences/non-finite failures: **0**

## 2. Main finding: internal impulse mechanism did not activate

At the baseline threshold (0.0015) and impulse cost (0.025), the full Ω condition generated **zero internal impulses in all 180 B-full runs** (3 dimensions × 2 scales × 30 seeds).

The no-potential, no-internal-impulse and no-memory conditions consequently produced the same active-node and recovery-proxy results as B-full. The experiment therefore did **not** test whether potential-triggered impulses improve the system: the mechanism remained inactive.

This is a negative implementation result, not evidence that the Ω hypothesis is false. It shows that this operationalization, with these parameters and this local funding rule, failed to instantiate the proposed mechanism.

## 3. Dominant effect: H2 emission

The clearest observed difference was between B-full and B-no-H2. Removing H2 removed nearly all of the additional active nodes and returned activity close to the conventional control.

Mean active-node counts (B-full vs A-control):
- 2D small: 11.25 vs 5.25; large: 10.59 vs 5.13.
- 3D small: 11.81 vs 6.87; large: 11.31 vs 6.25.
- 4D-spatial small: 13.39 vs 7.16; large: 11.96 vs 5.75.

This is attributable to the implemented H2 rule: it releases its reservoir into the visible channel. It is **not** evidence that a three-horizon architecture is superior. H1 and H3 had small or negligible effects under the chosen locations and coefficients. H2 also concentrates output in one channel, so final spectral entropy collapses in B-full. This reveals a strong implementation asymmetry.

## 4. Sensitivity sweep

A separate exploratory sweep varied potential threshold (10⁻⁴, 10⁻⁵, 10⁻⁶) and impulse cost (10⁻⁵, 10⁻⁶), using 30 seeds per dimension and the small-scale geometries: **540 additional runs**.

- threshold 10⁻⁴: no internal impulses in any tested dimension;
- threshold 10⁻⁵: 2D produced 8 impulses per run; 3D and 4D produced none;
- threshold 10⁻⁶: 3D produced 1 impulse per run; 4D-spatial produced 24 per run; 2D produced none.

The same counts appeared for both tested impulse costs because local available medium was sufficient for the observed triggers. This response is highly non-monotonic and dimension-dependent. It is not robust evidence of emergent activity.

## 5. Recovery and energy-accounting limitations

The reported recovery proxy is based on relative change in mean potential before and after a phase perturbation. It is **not** a direct measure of reconstruction of the pre-perturbation organization and must not be interpreted as recovery or adaptation.

The field/reservoir/medium total is a model budget proxy, not conserved physical energy. The implementation includes damping and medium feed and does not yet provide a complete source/sink ledger or strict budget closure. No physical energy claim is justified.

## 6. What is supported

1. 1,800 baseline runs and 540 exploratory sensitivity runs completed without numerical divergence.
2. At baseline settings, no potential-triggered internal impulses occurred.
3. H2's chosen emission rule increased active-node count and concentrated activity in one channel.
4. The impulse threshold response is non-monotonic across dimensions.
5. The current implementation does not faithfully instantiate all Ω operators or validate the three-horizon hypothesis.

Not supported:
- Ω is superior to conventional mathematics or networks;
- the system is alive, conscious or intelligent;
- H1/H2/H3 correspond physically to black holes, stars or Earth;
- the model demonstrates self-sustaining cycles, adaptation or structural recovery;
- the simulated channels reproduce the physical electromagnetic spectrum.

## 7. Required corrections

1. Replace H2-only visible-band emission bias with a justified channel-selection rule or controlled channel allocation.
2. Give each horizon a separately testable state transition and coupling; add tests proving each horizon is active in its intended direction.
3. Normalize potential so thresholds are comparable across dimensions and graph sizes, or preregister dimension-specific thresholds from an independent pilot.
4. Define a resource ledger with explicit sources, sinks, damping and transfers; assert closure within tolerance.
5. Define the internal impulse funding source and verify that it can activate without hidden energy creation.
6. Define a true pattern-recovery metric, a no-perturbation control and repeated perturbation trials.

**Decision:** Ω-Light-02 v0.1 implementation is not accepted as a successful test of the central hypothesis. It is retained as a diagnostic baseline. Next step is model repair, not a positive claim.

## 8. Reproducibility artifacts

The local execution bundle contains:
- `omega_light_02_run.py` — rerun script;
- `omega_light_02_config.json` — configuration;
- `omega_light_02_raw_runs.csv` — 1,800 baseline run rows;
- `omega_light_02_parameter_sensitivity.csv` — 540 sensitivity run rows;
- `omega_light_02_summary.csv` — grouped results;
- `omega_light_02_paired_contrasts.csv` — paired active-node contrasts.

The script passed Python bytecode compilation. SHA-256 hashes are included in the local execution bundle.

## 9. Standalone rerun status

The bundled Python script passed `py_compile`. A separate clean command-line replay was attempted but exceeded the available execution window before completion; therefore, independent end-to-end replay of the exported script is **not yet verified**. The reported run counts and values are from the completed notebook executions in this session. Do not treat the standalone script as independently replay-validated yet.
