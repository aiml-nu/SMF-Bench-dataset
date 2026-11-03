---
type: Operation
title: iterative compensation
description: Repeated tool correction using new simulations so that no compensation factor is needed and accuracy keeps improving.
tags: []
sources:
- id: R0083
  resource: /references/R0083.md
  title: 'Springback Compensation: Fundamental Topics and Practical Application'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Repeated tool correction using new simulations so that no compensation factor is needed and accuracy keeps improving.

# Key facts

- Iterative compensation does not require a compensation factor and can give significantly higher geometrical accuracy than one-step compensation.[^R0083]
- Late iterations should use a normal distance field between reference and springback meshes, because shape deviation vectors become tangential to the blank and cannot be compensated effectively.[^R0083]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)
- [displacement adjustment method](/springback_residual/displacement-adjustment-method.md)
- [compensation factor](/springback_residual/compensation-factor.md)

[^R0083]: Springback Compensation: Fundamental Topics and Practical Application (2006), p. 3, 4, 5
