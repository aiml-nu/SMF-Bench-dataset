---
type: Operation
title: prestress
description: Initial tensile stress given to a membrane, needed for stiffness and stabilisation in static analysis.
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

Initial tensile stress given to a membrane, needed for stiffness and stabilisation in static analysis.

# Key facts

- A tensile prestress is necessary in membranes used alone to avoid singularity, and geometric nonlinearity must be enabled in the study step to include its effect.[^R0077]
- Prestress is not needed when inertia is included in dynamic analysis, though a small prestress can stabilise the initial state.[^R0077]
- Initial stress is entered as an in-plane force N0 per unit length or as stress multiplied by membrane thickness; in nonlinear analysis it is interpreted as second Piola-Kirchhoff stress with Green-Lagrange strain.[^R0077]

# Related concepts

- [membrane](/process_design_simulation/membrane.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [initial stress and strain](/process_design_simulation/initial-stress-and-strain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 672, 677, 685
