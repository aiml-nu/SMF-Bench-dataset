---
type: Phenomenon
title: frictional contact
description: Contact between bodies that resists relative tangential motion, so shear forces can develop; it is path dependent and affects solver behaviour.
tags: []
sources:
- id: R0073
  resource: /references/R0073.md
  title: 'ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Contact between bodies that resists relative tangential motion, so shear forces can develop; it is path dependent and affects solver behaviour.

# Key facts

- Friction dissipates energy, so frictional contact response is path dependent and the loading must follow the physical loading sequence with small time steps.[^R0073]
- Friction is affected by the contacting materials and lubricants, surface roughness, temperature and relative velocity, and can only be approximated mathematically.[^R0073]
- Friction can make the system stiffness matrix unsymmetric; unsymmetric solvers are much more expensive, so symmetrization is used where possible and the unsymmetric option is enabled only when convergence requires it.[^R0073]
- A higher friction coefficient makes an unsymmetric solver more likely to be needed for reliable convergence.[^R0073]

# Related concepts

- [coulomb friction law](/tribology/coulomb-friction-law.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [time step controls](/process_design_simulation/time-step-controls.md)
- [rigid body motion](/process_design_simulation/rigid-body-motion.md)

[^R0073]: ANSYS Mechanical Advanced Connections, Module 02: Interface Treatment (Release 17.0) (2016), p. 28, 29, 31, 32, 33
