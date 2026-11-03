---
type: Operation
title: shell offset
description: Placing the shell midsurface at a distance along the normal from the meshed surface, so that the reference surface and midsurface differ.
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

Placing the shell midsurface at a distance along the normal from the meshed surface, so that the reference surface and midsurface differ.

# Key facts

- The offset is applied along the shell surface normal, and loads and boundary conditions are assumed to act at the midsurface, so an in-plane force on an offset shell produces bending.[^R0077]
- In the interface, a relative offset equal to +1 puts the shell bottom surface on the meshed boundary and -1 puts the top surface there.[^R0077]
- Integration is performed over the reference surface and multiplied by an area scale factor to account for curvature differences between midsurface and reference surface.[^R0077]

# Related concepts

- [shell midsurface kinematics](/process_design_simulation/shell-midsurface-kinematics.md)
- [mitc shell formulation](/process_design_simulation/mitc-shell-formulation.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 592, 593, 614, 622
