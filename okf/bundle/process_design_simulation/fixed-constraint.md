---
type: Operation
title: fixed constraint
description: Boundary condition that fully constrains a geometric entity so that all displacements and rotations are zero.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Boundary condition that fully constrains a geometric entity so that all displacements and rotations are zero.

# Key facts

- A fixed constraint sets displacements to zero in all directions and rotational degrees of freedom to zero where present.[^R0077]
- Thermal expansion can be added to a fixed constraint or prescribed displacement to prescribe deformation caused by temperature change, which can reduce the resulting stresses.[^R0077]

# Related concepts

- [prescribed displacement](/process_design_simulation/prescribed-displacement.md)
- [rigid domain](/process_design_simulation/rigid-domain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 516, 518
