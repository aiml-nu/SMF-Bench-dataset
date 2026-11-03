---
type: Model
title: lower bound theorem
description: 'The lower bound theorem of limit analysis: a statically admissible, yield-respecting stress field gives a load multiplier not exceeding the true collapse load.'
tags:
- limit analysis
- lower bound
- static approach
- collapse load
- safety factor
- yield criterion
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The lower bound theorem is a limit analysis result stating that a statically admissible stress field, satisfying equilibrium and stress boundary conditions without violating the yield condition, supports a load that cannot exceed the true collapse load [^R0051]. Such a stress field therefore gives a collapse multiplier at or below the true value, and the largest statically admissible multiplier is the safety factor [^R0051]. The theorem uses only equilibrium and yield and does not consider body kinematics [^R0051].

# Key facts

### Principle
- A statically admissible stress field satisfies equilibrium, stress boundary conditions and nowhere violates the yield condition [^R0051].
- A stress field that nowhere violates the yield criterion and is in equilibrium with the loads gives a multiplier that is a lower bound (safety factor) on the collapse load [^R0051].
- The largest statically admissible multiplier is the safety factor [^R0051].

### Discretized and element-wise construction
- In this approach the lower bound is built by applying upper bound solutions to isolated elements loaded with equilibrated fluxes from a flux equilibration method, then summing element contributions [^R0051].
- Inter-element edge tractions must be equal from both sides of an edge and in equilibrium with external forces on each macro-element to give a valid lower bound [^R0051].
- The integrated lower bound sums local elemental collapse multipliers weighted by their share of unit external work, and is preferred over the minimiser approach, which localises dissipation [^R0051].
- The simple minimiser approach for the lower bound gave bounds far from the static carrying capacity, so a weighted element-wise formulation with local collapse multipliers and local external work rates was adopted instead [^R0051].
- The lower bound is built from elemental local problems after flux equilibration, so the static solution needs only kinematic solutions and no stress-based finite element analysis [^R0051].
- A purely static discretization approximates the collapse multiplier from below because the maximization runs over a subset of admissible stress fields [^R0051].

# Equations

- Lower bound multiplier as a sum of element contributions: $\lambda^{L} = \sum_e \lambda_e \, \Phi_e(\bar{v}_e)$, where $\lambda^{L}$ is the lower bound multiplier, $\lambda_e$ is the local collapse multiplier of element $e$, and $\Phi_e$ is the local external load work rate of the equilibrated load on element $e$ [^R0051].
- Integrated lower bound: $\gamma_h=\sum_e \gamma_e^h\,\Pi_e^{ext}(\mathbf{v}_e^H)$, where $\gamma_h$ is the integrated lower bound, $\gamma_e^h$ is the local collapse multiplier of element $e$, and $\Pi_e^{ext}(\mathbf{v}_e^H)$ is the external work rate of the coarse velocity field on element $e$ [^R0051].

# Related concepts

- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [bound gap](/testing_characterisation/bound-gap.md)
- [limit analysis](/plasticity/limit-analysis.md)
- [flux equilibration](/process_design_simulation/flux-equilibration.md)
- [statically admissible stress field](/plasticity/statically-admissible-stress-field.md)
- [limit load multiplier](/process_design_simulation/limit-load-multiplier.md)
- [flux equilibration method](/process_design_simulation/flux-equilibration-method.md)
- [limit load](/formability_failure/limit-load.md)
- [limit analysis theorems](/process_design_simulation/limit-analysis-theorems.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 29, 39, 52, 90, 91, 96, 101, 102, 117, 118, 124, 125, 126, 206, 212
