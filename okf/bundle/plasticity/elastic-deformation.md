---
type: Phenomenon
title: elastic deformation
description: Reversible deformation that occurs below the yield limit and fully recovers when the load is removed, storing energy as elastic strain energy.
tags:
- elasticity
- springback
- hookes law
- yield
- strain energy
- sheet forming
sources:
- id: R0031
  resource: /references/R0031.md
  title: 'Manufacturing Science-I, Unit-3: Metal Forming Process'
- id: R0036
  resource: /references/R0036.md
  title: Lecture 4 - Yield Criteria
- id: R0079
  resource: /references/R0079.md
  title: In-situ springback compensation in incremental sheet forming
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Elastic deformation is reversible deformation in which atoms are displaced from their equilibrium positions and return when the load is removed. It occurs under loads below the elastic limit or yield limit, and the energy expended is stored as elastic strain energy and fully recovered on unloading [^R0031][^R0403][^R0036]. Its behaviour is governed by Hooke's law [^R0031][^R0403].

# Key facts

### Behaviour and governing law
- Under loads below the elastic limit, atoms are displaced from equilibrium and regain their original positions when the load is removed [^R0031].
- Hooke's law is obeyed during elastic deformation up to the elastic limit [^R0403][^R0031].
- In the elastic region all deformation is recovered when the applied stress is unloaded to zero [^R0036].
- Elastic deformations are reversible; the energy expended is stored as elastic strain energy and completely recovered when load is removed [^R0403].

### Relevance in forming
- Elastic deformation is unwanted in forming because it recovers after the load is removed, undoing the intended work [^R0485].
- In bulk deformation such as forging, rolling and extrusion, plastic strain is so large that the elastic part is insignificant [^R0485].
- In sheet forming, plastic deformation is not much bigger than elastic deformation, so elastic recovery is significant [^R0485].

### Offline elastic modelling example
- An elastic model used Young's modulus of 68 GPa and Poisson ratio of 0.3 as the only material inputs, with linear shell elements of about 2 mm by 2 mm [^R0079].
- Displacement response to a vertical point load was fitted by a power function, which agreed well with simulated values for an intermediate cone at 14 mm depth [^R0079].

# Equations
- $\Delta z = a\,F_z^{\,b}$, the fitted power-law relation between vertical point load $F_z$ and elastic deflection $\Delta z$ at a control point, where $a$ and $b$ are fitted stiffness parameters [^R0079].

# Practical guidance
- Elastic recovery (springback) must be accounted for in sheet forming because it undoes part of the intended shape after the tool is removed [^R0485]. An offline elastic model using Young's modulus and Poisson ratio with a point-load power-law fit can estimate springback displacement [^R0079].

# Related concepts

- [plastic deformation](/plasticity/plastic-deformation.md)
- [springback](/springback_residual/springback.md)
- [young's modulus](/plasticity/young-s-modulus.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [control point](/process_design_simulation/control-point.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0031]: Manufacturing Science-I, Unit-3: Metal Forming Process (2020), p. 1
[^R0036]: Lecture 4 - Yield Criteria (), p. 2
[^R0079]: In-situ springback compensation in incremental sheet forming (2019), p. 3
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 14, 31, 32
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 6
