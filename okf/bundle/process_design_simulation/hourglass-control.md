---
type: Operation
title: hourglass control
description: Stabilisation technique for zero-energy (hourglass) modes in reduced integration elements.
tags: []
sources:
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Stabilisation technique for zero-energy (hourglass) modes in reduced integration elements.

# Key facts

- Reduced integration solid elements exhibit hourglass or zero-energy modes that require stabilisation; they lower element stiffness and overestimate springback.[^R0288]
- Fully integrated linear elements can be too stiff in bending due to shear and volume locking, so selectively reduced integration elements with incompatible modes are preferred for bending.[^R0288]

# Related concepts

- [springback](/springback_residual/springback.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 19
