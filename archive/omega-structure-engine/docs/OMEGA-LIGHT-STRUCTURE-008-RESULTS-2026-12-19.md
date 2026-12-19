# OMEGA-LIGHT-STRUCTURE-008 — Results

**Status:** exploratory controlled comparison; not preregistered.  
**Date:** 2026-12-19

## Aggregate results
Five seeds per condition; eight nodes; final time t=60.

| Condition | Mean edges | Degree centralization | Largest component fraction | Degree entropy |
|---|---:|---:|---:|---:|
| No drive | 9.4 | 0.200 | 0.725 | 0.949 |
| Drive, chirp 0 | 8.0 | 0.114 | 0.575 | 0.939 |
| Drive, chirp 1 | 8.0 | 0.190 | 0.725 | 0.936 |
| Drive, chirp 3 | 7.6 | 0.171 | 0.575 | 0.956 |
| Drive, chirp 6 | 8.6 | 0.200 | 0.625 | 0.947 |

Mean edge turnover from the previous sampled time ranged from 0.723 (no drive) to 0.794 (chirp 6).

## Paired no-drive versus chirp-3
Across five same-seed pairs, edge-count differences (drive minus no-drive) were [-3, +1, -3, -4, 0]. Degree-centralization differences were [+0.143, +0.143, -0.048, -0.190, -0.190]. Largest-component differences were [0, -0.25, -0.375, -0.25, +0.125].

The direction is not consistent across seeds. In this pilot, chirp-3 did not reproducibly increase edge count, centralization, or largest-component size.

## Interpretation
1. No-drive networks self-organize: spontaneous link accumulation is present without the light-like forcing.
2. The drive conditions differ from the no-drive baseline in some metrics, but effects vary with chirp and seed.
3. The pilot does **not** support a general claim that light creates centers or increases structural organization.
4. Structural change and link accumulation are not the same quantity: edge count, component structure, centralization, entropy, and turnover must be tracked separately.

## Verification
- Six local unit tests passed.
- Weight matrices remained symmetric and bounded; maximum row sum was 1.5.
- No GitHub Actions/CI result is claimed here.

## Limitations
This is a classical phenomenological network, not a physical light-matter simulation. The external drive is a prescribed phase forcing and does not model photons or energy exchange. Learning and group-memory rules are assumptions of the toy model. The network is small (8 nodes), uses five seeds, and uses a fixed edge threshold. These results are not evidence of a universal law or a physical mechanism.
