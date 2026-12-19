# OMEGA-SPECTRUM implementation 001
Date: 2026-12-19
Status: implementation baseline; not a physical spectrum survey.

## Delivered
- Dependency-free registry and experiment-record validation.
- Finite logarithmic frequency grid with endpoint inclusion and minimum points per decade.
- Named-band grid helper; open-ended gamma requires an explicit finite upper bound.
- Unit tests for grid monotonicity, endpoints, invalid ranges, open-ended gamma, registry shape and record requirements.

## Scope boundary
This code generates coordinates and validates metadata. It does not solve Maxwell equations, quantum dynamics, material response, radiation transport or nuclear interactions. A frequency grid is not itself a physical experiment. Each segment requires a model validated for its material and interaction mechanism.

## Reproduction protocol for archived experiments 001–008
1. Recover canonical source, tests, protocol, results and original repository commit.
2. Record source commit and SHA-256 for every input.
3. Recreate the declared runtime and dependencies without silently porting code.
4. Run original tests unchanged.
5. Re-run each experiment with archived parameters and seeds.
6. Compare outputs using declared tolerances.
7. Run negative controls and convergence checks from each protocol.
8. Store raw outputs, environment manifest, command, logs and comparison report.
9. Mark replicated only after independent execution and all declared checks pass; otherwise record diverged, blocked or not_reproducible.

## Current status
This implementation is a baseline. It does not claim that archived experiments have already been re-executed.
