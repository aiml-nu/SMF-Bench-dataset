---
type: Model
title: elastic-viscoplastic analysis
description: Finite element approach for sheet forming that adds rate-dependent (viscoplastic) behaviour to elastic and plastic deformation, solved incrementally with nodal velocities.
tags:
- viscoplasticity
- finite element
- sheet forming
- nodal velocity
- incremental analysis
- rate dependence
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The elastic-viscoplastic analysis is a finite element formulation for sheet forming that includes rate-dependent (viscoplastic) constitutive behaviour alongside elastic and plastic deformation. It is derived from the virtual work theorem and solved incrementally in terms of nodal velocities. The formulation yields a global stiffness system that contains a viscoplastic force-rate term. [^R0455]

# Key facts

### Formulation and elements
- The formulation is written from the virtual work theorem and gives the global system K U = F(VP) + F, where U is the global nodal velocity vector and F(VP) is the viscoplastic force-rate vector. [^R0455]
- Elements are flat membrane elements for plane-strain (Case I) problems and truncated cone elements for axisymmetric (Case II) problems, with displacements linear within each element. [^R0455]

### Contact
- Contact with the punch is enforced by a constraint that the node velocity equals the punch velocity. [^R0455]
- For slipping nodes, the friction law relates tangential and normal contact force components through the friction coefficient. [^R0455]

### Computational cost and step size
- Computation cost is roughly 10 to 15 times that of an elastic-plastic calculation of the same problem. [^R0455]
- In the hemispherical punch case the average step size is about 1e-4 of the punch radius. [^R0455]
- The step size is controlled by an added criterion limiting the incremental effective stress, Max(sigma_e) dt <= delta_u K, with delta_u = 0.003. [^R0455]

# Equations
- $K\,U = F^{(VP)} + F$, where $K$ is the global stiffness matrix, $U$ is the global nodal velocity vector, $F^{(VP)}$ is the viscoplastic force-rate vector and $F$ is the nodal force-rate vector. [^R0455]
- Step-size criterion: $\max(\sigma_e)\,\Delta t \le \delta_u K$, where $\sigma_e$ is the effective stress, $\Delta t$ the time increment, $\delta_u = 0.003$ and $K$ the limiting quantity as given in the source. [^R0455]

# Practical guidance
- Expect computation cost roughly 10 to 15 times that of an elastic-plastic calculation of the same problem. [^R0455]
- Control the time step with the incremental effective-stress criterion using delta_u = 0.003. [^R0455]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [punch stretching](/formability_failure/punch-stretching.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [overstress model](/rate_temperature/overstress-model.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 387, 388, 389, 390, 395
