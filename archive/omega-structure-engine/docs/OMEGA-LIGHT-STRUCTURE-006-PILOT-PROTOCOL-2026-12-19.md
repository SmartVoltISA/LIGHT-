# OMEGA-LIGHT-STRUCTURE-006 — adaptive-network pilot protocol

Date: 2026-12-19

**Chronology:** documented after exploratory design and runs; this is not preregistration.

## Question
Can an initially empty network form weighted relations through reciprocal interactions, and how does external phase-shaped forcing affect that organization?

## Model
Eight classical phase oscillators. Each element has phase theta_i and intrinsic frequency omega_i. Each pair has a symmetric adaptive weight W_ij initially zero. Phase dynamics are coupled through current weights. Weight dynamics use a Hebbian-like rule based on phase agreement, with decay and a per-node connection budget. External forcing acts for 30 time units, followed by 50 units of free evolution.

d(theta_i)/dt = omega_i + (K/N) sum_j W_ij sin(theta_j-theta_i) + A(t) sin(phi_light(t)-theta_i)

dW_ij/dt = eta max(cos(theta_i-theta_j)-c0, 0) - mu W_ij

Weights are symmetric, bounded [0,1], and constrained by a row-sum budget. Reporting graph threshold: W_ij > 0.25.

## Controls
- Fixed zero graph: adaptive weights disabled, drive retained.
- Adaptive network without external drive.
- Five initial-condition seeds per chirp.

## Metrics
Global phase order parameter, weighted edge mass, thresholded edge count, connected-component sizes, largest-component fraction, and weight constraints.

## Limits
Classical phenomenological model. The learning rule is stipulated, not derived from electrodynamics or a material mechanism. Graph components depend on threshold. Finite-time snapshots do not prove asymptotic stability or a universal law.
