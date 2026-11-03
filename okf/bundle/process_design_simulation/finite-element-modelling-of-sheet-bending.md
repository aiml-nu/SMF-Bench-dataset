---
type: Model
title: finite element modelling of sheet bending
description: Large-deformation, plane-strain, elastic-plastic FE simulation of bending with rigid dies and contact, used to predict springback.
tags: []
sources:
- id: R0397
  resource: /references/R0397.md
  title: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Large-deformation, plane-strain, elastic-plastic FE simulation of bending with rigid dies and contact, used to predict springback.

# Key facts

- Bending analyses were treated as plane strain 2D problems with large displacement, Updated Lagrangian formulation, and four-node quadrilateral elements refined where needed.[^R0397]
- Materials were isotropic elastic-plastic with von Mises yield criterion; dies were modeled as rigid and contact nonlinearity was included.[^R0397]
- Geometric, material and boundary condition nonlinearities were all present in the bending models.[^R0397]

# Related concepts

- [springback](/springback_residual/springback.md)
- [coulomb friction model](/tribology/coulomb-friction-model.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0397]: Springback Analysis in Bending Through Finite Element Method Based Artificial Neural Networks (2013), p. 13, 14
