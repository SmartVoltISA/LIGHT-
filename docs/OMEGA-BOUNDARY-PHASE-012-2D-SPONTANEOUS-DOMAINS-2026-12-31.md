# Ω-BOUNDARY-PHASE-012 — 2D spontaneous domains and coarsening

Date: 2026-12-31

## Objective

Remove prescribed domain geometry and test whether a two-dimensional system, initialized near a homogeneous unstable state with small random perturbations, spontaneously develops domains and interfaces. Track interface geometry and coarsening over time.

## Model

Scalar Allen–Cahn equation:
`dm/dt = D ∇²m + R m − U m³`.

Periodic square grid, N=96, dt=0.1, 800 explicit Euler steps, D=R=U=1. Initial state is independent Gaussian noise with standard deviation 0.08 around m=0. Ten independent seeds (0–9). Checkpoints at t=0,1,2.5,5,10,20,40,80.

The linear term Rm makes m=0 unstable for R>0. The nonlinear term saturates the order parameter near ±√(R/U). The Laplacian couples neighbouring sites and penalizes sharp interfaces.

## Measured quantities

- Interface-edge count: number of nearest-neighbour bonds with opposite signs, including periodic wraparound. This is the primary interface-length proxy.
- Positive/negative connected-component counts from ordinary 4-neighbour labeling. These labels are **not merged across opposite periodic seams**, so component counts are diagnostic and may overcount.
- Mean order parameter.
- Discrete free-energy density, using centered finite differences:
  `f = D/2 |∇m|² − R/2 m² + U/4 m⁴`.

## Results

Median interface-edge counts across ten seeds:

| Time | Median edges | Min–max |
|---:|---:|---:|
| 0 | 9,225 | 9,116–9,326 |
| 1 | 3,090 | 2,886–3,168 |
| 2.5 | 1,937 | 1,846–1,998 |
| 5 | 1,368 | 1,312–1,482 |
| 10 | 992 | 912–1,142 |
| 20 | 748 | 648–868 |
| 40 | 561 | 412–694 |
| 80 | 390 | 244–508 |

The interface-edge count declines in every seed from the highly fragmented initial state. Median free-energy density falls from approximately 2.44×10⁻⁵ at t=0 to −0.2204 at t=80. This is consistent with Allen–Cahn gradient-flow relaxation and domain coarsening.

At t=80, raw component labels vary between seeds; examples include one large positive component with several negative components. This is not a stable universal final topology. The finite system has not necessarily reached equilibrium.

## Control

A separate run with R=−1 (linearly stable homogeneous state), same noise amplitude and seed, decayed to RMS order parameter approximately 3.61×10⁻⁴⁰ after 80 time units. This supports the interpretation that spontaneous domain formation in the main runs is associated with the unstable homogeneous state (R>0), not merely the numerical noise.

## Interpretation

The model spontaneously generates a 2D mosaic of positive and negative domains from small random perturbations. Interfaces form without prescribing their number or geometry, then their total grid-edge length decreases as domains coarsen.

This is a meaningful computational result for the selected Allen–Cahn model. It does **not** establish a universal physical law, a preferred number of domains, or a four-boundary structure. The initial mean is close to zero but not constrained to be exactly zero; Allen–Cahn dynamics do not conserve the spatial mean. The periodic domain and finite size also affect late-time morphology.

## Reproducibility

- Script: `experiments/omega_boundary_phase_012.py`.
- Results: `experiments/results/omega_boundary_phase_012_results.json`.
- Dependencies: NumPy and SciPy.
- Ten fixed seeds, explicit parameters and checkpoint times are encoded in the script.

## Next test

Repeat with conserved Cahn–Hilliard dynamics and compare coarsening laws and interface-length decay under matched grid, domain size and initial noise. Then test grid/time-step convergence and larger domains before making scaling claims.
