---
type: Model
title: finite element simulation of incremental sheet forming
description: Finite element method (FEM) simulation of incremental sheet forming, used to predict thinning, tool forces and formability.
tags:
- incremental sheet forming
- finite element method
- simulation
- sheet thinning
- formability
- error estimation
sources:
- id: R0405
  resource: /references/R0405.md
  title: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Finite element method (FEM) simulation is used to model incremental sheet forming (ISF). It gives insight into sheet thinning, forming forces and formability before or during process development. FEM can represent time-dependent deformation in which one region's deformation depends on another's.

# Key facts

### Capabilities
- FEM can perform time-dependent simulations in which deformation in one area depends on deformation occurring in another area [^R0405]
- FEM simulation defines boundary conditions including point and distributed forces, thermal effects such as applied heat, and positional constraints [^R0405]
- FEM helps engineers spot vulnerabilities in a part geometry and gives detailed visualization that can be used to improve a new design [^R0405]

### Benefits for ISF
- In ISF, FEM greatly helps by predicting sheet thinning, the types and magnitude of forces on the forming tool, and sheet formability [^R0405]

### Open research topics
- Current research topics in ISF FEM include error estimation and adaptive mesh refinement [^R0405]
- A need exists for a priori and a posteriori error estimation approaches [^R0405]

# Practical guidance
- Use FEM before or during process development to anticipate thinning, tool forces and formability in ISF, and to identify geometric vulnerabilities in a part design [^R0405]

# Related concepts

- [incremental sheet forming](/process_design_simulation/incremental-sheet-forming.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [forming force](/process_design_simulation/forming-force.md)
- [formability](/formability_failure/formability.md)

[^R0405]: Handbook of Flexible and Smart Sheet Forming Techniques (ed. Ajay et al.) (2023), p. 155
