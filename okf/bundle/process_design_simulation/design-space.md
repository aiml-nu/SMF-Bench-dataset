---
type: Property
title: design space
description: The region of the model volume whose elements are treated as design variables in topology optimization, as opposed to the non-design space held fixed.
tags: []
sources:
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The region of the model volume whose elements are treated as design variables in topology optimization, as opposed to the non-design space held fixed.

# Key facts

- The entire volume underneath the non-design surfaces was set as available design space for the die, and its elements are the design variables.[^R0147]
- Optimizing the whole die gave better results than optimizing half of it with a symmetry plane, which biased material toward elements near the symmetry surface.[^R0147]

# Related concepts

- [topology optimization](/process_design_simulation/topology-optimization.md)
- [non-design space](/process_design_simulation/non-design-space.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 54, 57, 59, 77
