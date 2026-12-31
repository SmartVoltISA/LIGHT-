# Ω-BOUNDARY-PHASE-007 — Numerical convergence and stability audit
Date: 2026-12-31

## Objective
Determine whether the four phase interfaces persist under grid and time-step refinement, and distinguish numerical instability from physical behavior.

## Model
`dm/dt = D d²m/dx² - (m³-m) + h(x,t)`

Parameters: D=0.15; domain [-12,12]; final time 20; initial state m=-1; zero-flux boundaries; two Gaussian sources, amplitude 0.55, width 1, separation 6. A boundary is defined operationally as a zero crossing of m.

This is a synthetic phase-field model. The order parameter is not calibrated to a named material.

## Grid convergence

| Grid points | dx | dt | Zero crossings | Max root error vs 801 grid |
|---:|---:|---:|---:|---:|
| 201 | 0.12 | 0.004 | 4 | 0.0021632 |
| 401 | 0.06 | 0.002 | 4 | 0.0004100 |
| 801 | 0.03 | 0.0005 | 4 | reference |

Reference roots at 801 points:
`[-5.08246102, -0.91659770, 1.58634294, 5.78453530]`.

The maximum root-position discrepancy decreases with refinement. All three stable grids retain four zero crossings.

## Time-step convergence
At 401 grid points, comparing dt=0.002 and dt=0.001 gave a maximum root-position difference of approximately `3.66e-5`.

## Stability audit
An attempted 801-point run with dt=0.004 became unstable and produced overflow/non-finite values. Reducing dt to 0.0005 restored finite results. This is a numerical stability failure, not a physical phenomenon.

## Interface descriptors
The four zero crossings have distinct positions and slightly different local gradients and model-defined local energy integrals. The energy integral comes from the model's chosen functional; it is not measured physical energy.

## Result
**PASS — within this synthetic model and tested stable numerical settings:** the four-interface configuration persists across tested grids and time steps, and root positions converge.

**NOT PROVEN:** that four is a universal count, that the interfaces are elementary or independent physical entities, or that the model describes a real material.

## Next test
Choose a real material and measurable order parameter (for example, calibrated phase fraction, magnetization, density, or concentration), then compare the model against measurements with independently fixed parameters.
