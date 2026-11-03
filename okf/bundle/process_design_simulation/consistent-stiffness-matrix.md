---
type: Operation
title: consistent stiffness matrix
description: Tangent stiffness at integration points derived from the return mapping algorithm for finite element simulation.
tags: []
sources:
- id: R0302
  resource: /references/R0302.md
  title: 'Strain path dependency in sheet metal: Experiments and models'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Tangent stiffness at integration points derived from the return mapping algorithm for finite element simulation.

# Key facts

- The consistent stiffness is obtained from the Jacobian of the return mapping residuals by eliminating the internal state variables via a Schur-type reduction.[^R0302]

# Equations

- $\frac{\partial\sigma}{\partial\varepsilon}=\left(K_{11}-K_{12}K_{22}^{-1}K_{21}\right)^{-1}$ — Consistent tangent stiffness; K blocks are submatrices of the Jacobian of the residual system.[^R0302]

# Related concepts

- [return mapping algorithm](/process_design_simulation/return-mapping-algorithm.md)

[^R0302]: Strain path dependency in sheet metal: Experiments and models (2009), p. 93
