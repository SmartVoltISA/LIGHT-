# OMEGA-LIGHT-STRUCTURE-007 — group-level feedback pilot protocol

Date: 2026-12-19

**Chronology:** This protocol was written after exploratory implementation and runs. It is not preregistration.

## Question
Can relations between elements generate emergent groups, and can group-level history feed back into the formation and persistence of lower-level links?

## Architecture
Eight classical phase oscillators begin with no links. A symmetric pairwise weight matrix W evolves from phase agreement. Connected components are inferred dynamically from W using a reporting threshold W_ij > 0.25; no group membership is assigned in advance.

A second symmetric matrix Q stores a decaying memory of whether two nodes belong to the same currently inferred component. Q then increases the learning gain of pairwise links. Thus the hierarchy is a feedback loop: pair links -> emergent components -> group memory -> altered pair-link learning.

## Equations
d(theta_i)/dt = omega_i + (K/N) sum_j W_ij sin(theta_j-theta_i) + A(t) sin(phi_light(t)-theta_i)

dW_ij/dt = eta * max(cos(theta_i-theta_j)-c0,0) * (1 + gamma Q_ij) - mu W_ij

dQ_ij/dt = rho * S_ij(W) * (1-Q_ij) - delta Q_ij

S_ij(W)=1 when i and j belong to the same connected component inferred from W, and 0 otherwise.

Weights are symmetric, bounded [0,1], and constrained by a per-node weight budget. Q is bounded [0,1].

## Controls
- Flat pairwise learning: Q feedback disabled.
- Fixed no-learning graph: both W and Q adaptation disabled.
- Hierarchical adaptive network without light forcing.
- Five initial-condition seeds and four drive chirps.

## Metrics
Edge count, connected-component sizes, largest-component fraction, mean Q, global phase order, weight symmetry and budget.

## Limits
Classical phenomenological network, not quantum electrodynamics or a material simulation. The learning rules are assumptions. Thresholded component identity is discontinuous and threshold-dependent. Finite-time behavior does not prove a stable attractor or universal Ω law.
