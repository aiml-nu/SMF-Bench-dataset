---
type: Operation
title: shape control
description: Closed-loop control of a discrete die forming press in which measured part shape error is fed back to adjust the die surface until the finished part matches the desired shape.
tags: []
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Closed-loop control of a discrete die forming press in which measured part shape error is fed back to adjust the die surface until the finished part matches the desired shape.

# Key facts

- In shape control, a tracing coordinate measuring machine measures the formed part, the controller computes the part error against the desired shape, and it commands a die shape change on a discrete die forming press.[^R0151]
- The shape control loop compares desired shape with measured shape to produce a shape error that drives a shape controller acting on the discrete die surface.[^R0151]

# Related concepts

- [discrete die forming](/tooling_equipment/discrete-die-forming.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 73
