---
type: Model
title: bbc2005 yield criterion
description: Plane-stress anisotropic yield criterion for sheets extended to 3D by modifying the out-of-plane shear stresses; used in Gurson-type modelling of voids.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Plane-stress anisotropic yield criterion for sheets extended to 3D by modifying the out-of-plane shear stresses; used in Gurson-type modelling of voids.

# Key facts

- BBC2005 was originally a plane stress criterion and must be extended to 3D before use in a Gurson-type model of a porous matrix.[^R0407]
- The 3D extension modifies only the out-of-plane shear stresses.[^R0407]

# Related concepts

- [gurson model](/formability_failure/gurson-model.md)
- [yld91 yield criterion](/plasticity/yld91-yield-criterion.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 163, 175
