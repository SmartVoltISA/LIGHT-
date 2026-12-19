# OMEGA-LIGHT-STRUCTURE-007 — group-level feedback results

Date: 2026-12-19

## Main result
The group layer was not preassigned. It was inferred from connected components of the evolving pairwise graph. A second matrix Q recorded whether pairs of nodes shared an emergent component; this group-level memory then increased the learning gain of their pairwise link.

## Same-seed comparison, chirp 3, seed 0
- Hierarchical feedback: edges/components at t=0: 0 / eight singletons; t=30: 10 / [4,4]; t=50: 6 / [4,2,2]; t=80: 9 / [8].
- Flat pairwise learning: t=0: 0 / eight singletons; t=30: 9 / [8]; t=50: 10 / [8]; t=80: 10 / [5,2,1].
- Fixed no-learning control: zero edges at all observations.
- Hierarchical network without light: 0 edges initially, 7 at t=30, 9 at t=50, and 11 at t=80.

The hierarchy changes the route of organization, not simply the final edge count. In this representative run it first formed two groups, then split, then merged into one connected component. The flat control merged earlier and later fragmented.

## Five-seed aggregate at chirp 3
Hierarchical feedback: mean 10.8 edges, mean largest-component fraction 0.775, mean group memory 0.609.
Flat pairwise learning: mean 8.2 edges, mean largest-component fraction 0.625.
Across hierarchical seeds, final components varied: [8], [7,1], [5,3], [6,2], [5,2,1]. There is no unique final topology.

## Does light create the hierarchy?
No. The no-light adaptive control also formed links and groups. In this model light is a modulator, not a necessary source of organization.

## Stability
The representative hierarchy changed component structure during free evolution after t=30. The result is dynamic persistence and history dependence, not a proven stationary structure or asymptotically stable attractor.

## Validation
Six local tests passed: empty-start link formation, bounded group memory, difference from flat learning, fixed-control behavior, weight symmetry/budget, and initial-condition sensitivity. GitHub Actions was not run.

## Decision
H1 is supported within this toy model: a second-order memory of emergent groups feeds back into pairwise link learning and changes the trajectory of organization. It does not prove a universal law. The group-memory rule is a chosen mechanism and needs comparison with alternative rules and null models.

## Next
Test threshold sensitivity, remove the discontinuous component-label rule in favour of a smooth community-membership measure, vary group-memory decay and feedback gain, and extend the free-evolution window. Only then evaluate whether persistent mesoscopic organization is robust.
