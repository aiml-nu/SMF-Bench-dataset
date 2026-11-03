---
type: Property
title: plastic compliance factor
description: Scalar multiplier d-lambda that sets the magnitude of plastic strain increment in the flow rule; it differs from the effective plastic strain increment in the non-simplified approach.
tags: []
sources:
- id: R0324
  resource: /references/R0324.md
  title: Stress Update Algorithm for Non-Associated Flow Metal Plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Scalar multiplier d-lambda that sets the magnitude of plastic strain increment in the flow rule; it differs from the effective plastic strain increment in the non-simplified approach.

# Key facts

- In the non-simplified approach the effective plastic strain increment is related to the compliance factor by the ratio of plastic potential to yield function, rather than assumed equal.[^R0324]
- Assuming equality of effective plastic strain increment and compliance factor simplifies implicit integration, but the paper keeps the non-simplified relation.[^R0324]

# Equations

- $d\varepsilon^p = d\lambda\, f_p / f_y$ — Effective plastic strain increment equals compliance factor d-lambda times ratio of plastic potential f_p to yield function f_y.[^R0324]

# Related concepts

- [plastic potential function](/plasticity/plastic-potential-function.md)
- [implicit stress update algorithm](/process_design_simulation/implicit-stress-update-algorithm.md)

[^R0324]: Stress Update Algorithm for Non-Associated Flow Metal Plasticity (2012), p. 3
