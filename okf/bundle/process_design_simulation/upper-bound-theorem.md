---
type: Model
title: upper bound theorem
description: Limit analysis principle that any kinematically admissible velocity field gives a collapse load multiplier at or above the true collapse load, so minimising over such fields gives the best upper bound.
tags:
- limit analysis
- upper bound
- kinematic approach
- collapse load
- plastic dissipation
- sheet metal forming
sources:
- id: R0036
  resource: /references/R0036.md
  title: Lecture 4 - Yield Criteria
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The upper bound theorem is a limit analysis result stating that a load estimate obtained by equating external work rate to internal plastic energy dissipation in a kinematically admissible velocity field is equal to or greater than the true collapse load. It considers only velocity modes and energy dissipation, without imposing stress equilibrium[^R0051][^R0036]. The smallest such estimate over all admissible fields is the best upper bound[^R0051].

# Key facts

### Principle and statement
- Any force estimate obtained by equating the rate of internal energy dissipation to the external work is equal to or greater than the correct force[^R0036].
- A kinematically admissible velocity field gives a collapse load multiplier (overload factor) at or above the true collapse multiplier[^R0051].
- The smallest kinematic multiplier is the best upper bound[^R0051].
- The upper bound multiplier is obtained by equating external work rate to total plastic dissipation for a chosen collapse mechanism[^R0051].
- The upper bound load is obtained from an assumed velocity field satisfying velocity boundary conditions and compatibility[^R0051].
- No equilibrium of the stress field is imposed in the upper bound theorem[^R0051].

### Computation
- The kinematic multiplier is the total plastic dissipation over all elements divided by the external load work rate of the normalised velocity field[^R0051].
- The velocity field is normalised so that the external work rate equals one, defining an affine hyperplane of admissible velocities[^R0051].
- The problem is formulated as minimising the plastic dissipation functional subject to unit external load work rate, solved by Lagrange multipliers[^R0051].
- The plastic dissipation is order-one homogeneous in velocity, so the tangent stiffness matrix is singular and one velocity component is fixed to remove the singularity[^R0051].
- A purely kinematic finite element discretization is an upper bound method, since discrete energy dissipation is exact on the velocity space and minimisation yields a value at or above the true collapse load[^R0051].
- Numerically, the upper bound is computed by minimising a Lagrangian functional with a Newton-Raphson tangent method, using a regularising parameter and degree-of-freedom reduction in the tangent matrix[^R0051].

# Equations
- Kinematic collapse multiplier: $\lambda^{U} = \sum_e \int_{V_e} \sigma_y \dot{\bar{\varepsilon}}\, dV / F^{T}u$, where $\sigma_y$ is the yield stress, $\dot{\bar{\varepsilon}}$ the equivalent strain rate, $F$ the external load vector and $u$ the nodal velocity vector[^R0051].
- Internal plastic dissipation: $\Pi_P(\mathbf{u})=\int_V \boldsymbol{\sigma}:\mathbf{d}\,dV$, where $\boldsymbol{\sigma}$ is the stress and $\mathbf{d}$ the strain-rate tensor[^R0051].
- Unit external work-rate constraint: $\mathbf{F}^T\mathbf{u}=1$, where $\mathbf{F}$ is the global external force vector and $\mathbf{u}$ the nodal velocity vector[^R0051].
- Kinematic overload factor: $\gamma^k\,\Pi_e(\dot u)=\Pi_p(\dot u)=\int D_p(\dot\varepsilon)\,dV$, where $\gamma^k$ is the multiplier equal to plastic dissipation over external work rate for velocity field $\dot u$[^R0051].

# Related concepts

- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [limit analysis](/plasticity/limit-analysis.md)
- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)
- [bound gap](/testing_characterisation/bound-gap.md)
- [upper-bound analysis](/process_design_simulation/upper-bound-analysis.md)
- [slab analysis](/process_design_simulation/slab-analysis.md)
- [slip-line field analysis](/process_design_simulation/slip-line-field-analysis.md)
- [kinematically admissible velocity field](/plasticity/kinematically-admissible-velocity-field.md)
- [limit load multiplier](/process_design_simulation/limit-load-multiplier.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [lagrange multiplier](/process_design_simulation/lagrange-multiplier.md)
- [limit load](/formability_failure/limit-load.md)

[^R0036]: Lecture 4 - Yield Criteria (), p. 6
[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 29, 39, 52, 55, 61, 63, 64, 71, 73, 105, 106, 107, 119, 121, 206, 212
