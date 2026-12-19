# OMEGA-LIGHT-STRUCTURE-004 — pilot protocol (2026-12-19)

## Status
This protocol formalizes the model after an initial exploratory run. It is **not preregistration**. The sweep is exploratory and needs independent replication.

## Question and hypotheses
At fixed spectral magnitude and integrated field intensity, can changing only spectral phase alter final correlation structure in a multi-element interacting material model?
H1: at least one final many-body metric (entanglement entropy, pair coherence, connected number correlation) changes across chirps.
H0: metrics do not change beyond numerical tolerance.

## Model
Three two-level sites (8-dimensional Hilbert space), initially all-ground. Site energies [0.00, 0.32, 0.71], nearest-neighbour XY hopping [0.22, 0.18], density interactions [0.10, 0.07]. A prescribed classical complex drive couples identically to all sites. Gaussian spectrum with quadratic phase; chirps [0, 0.5, 1, 2, 4, 8]. Dimensionless units.

## Controls and metrics
Same spectral magnitude and fluence; noninteracting control; state norm; pair coherence; connected number correlations; bipartite entropy S(site 0 | sites 1,2). Time-step convergence spot check at dt=0.005 versus 0.01.

## Limits
Fixed graph and couplings: no atom motion, bond rearrangement, or material phase transition is modelled. The classical field is prescribed, so total field-plus-matter energy closure is not tested. Positive result is a model-level control effect, not a new physical law or evidence that information creates energy.
