---
type: Process
title: inverse simulation
description: Finite element method that starts from the final part shape and solves for the initial blank shape by minimising the total energy.
tags: []
sources:
- id: R0321
  resource: /references/R0321.md
  title: Introduction to Sheet Metal Forming Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Finite element method that starts from the final part shape and solves for the initial blank shape by minimising the total energy.

# Key facts

- Inverse simulation finds node positions on the initial blank from the known final shape, solving a static non-linear problem by minimising internal strain energy minus external work.[^R0321]
- Tools are not modelled explicitly; their effect is included as external contact, friction and restraining forces.[^R0321]
- Simplifying assumptions (radial strain path, neglecting elastic strain) introduce errors estimated at 15 to 20% of deformation for most parts.[^R0321]

# Equations

- $\min_{u,v} \left[\Phi(\varepsilon(u,v)) - W(u)\right]$ — Total energy functional to minimise, with Phi internal strain energy and W work of external forces over displacements u and v.[^R0321]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [coulomb friction](/tribology/coulomb-friction.md)

[^R0321]: Introduction to Sheet Metal Forming Processes (2001), p. 31, 33, 34
