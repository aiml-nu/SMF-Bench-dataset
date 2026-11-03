---
type: Equipment
title: finite element mesh
description: Discretisation of the blank and tool surfaces used in forming and springback simulations; mesh size sets the deviation mapping radius and affects accuracy.
tags: []
sources:
- id: R0088
  resource: /references/R0088.md
  title: A method for modifying the forming tool geometry in order to compensate for springback effects
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Discretisation of the blank and tool surfaces used in forming and springback simulations; mesh size sets the deviation mapping radius and affects accuracy.

# Key facts

- Mesh convergence and the accuracy of implicit springback solutions are potential sources of error when compensating tools by simulation.[^R0088]
- The blank mesh can optionally be coarsened before springback simulation.[^R0088]

# Related concepts

- [springback](/springback_residual/springback.md)
- [deviation mapping](/process_design_simulation/deviation-mapping.md)
- [iterative compensation method](/process_design_simulation/iterative-compensation-method.md)

[^R0088]: A method for modifying the forming tool geometry in order to compensate for springback effects (2003), p. 4, 9
