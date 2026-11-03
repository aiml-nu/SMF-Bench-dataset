---
type: Model
title: shell midsurface kinematics
description: 'Geometric description of shell deformation in the shell interface: midsurface position, normal vector, and thickness coordinate interpolation used to derive strains.'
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

Geometric description of shell deformation in the shell interface: midsurface position, normal vector, and thickness coordinate interpolation used to derive strains.

# Key facts

- The thickness coordinate runs from -d/2 on the bottom side to +d/2 on the top side of a shell element, with the midsurface at zero.[^R0077]
- The position after deformation is assumed to vary linearly through the thickness, and the deformed normal is kept a unit vector in the nonlinear formulation, while a linearized form is used in geometrically linear analysis.[^R0077]
- Transverse shear and in-plane Green-Lagrange strains are expressed in covariant local components, and the normal strain in the thickness direction is ignored under the plane stress assumption.[^R0077]

# Related concepts

- [plane stress assumption](/process_design_simulation/plane-stress-assumption.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [shell offset](/process_design_simulation/shell-offset.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 591, 592
