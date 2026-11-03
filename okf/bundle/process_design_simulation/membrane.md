---
type: Model
title: membrane
description: Plane-stress-like element with no bending stiffness, suited to prestressed membranes or thin cladding on solids.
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

Plane-stress-like element with no bending stiffness, suited to prestressed membranes or thin cladding on solids.

# Key facts

- A membrane has no bending stiffness; when it is much thinner than its other dimensions, a membrane formulation is numerically better posed than a shell formulation.[^R0077]
- An unstressed membrane has no normal stiffness; out-of-plane stiffness comes from geometric nonlinearity (stress stiffening), so a tensile prestress is needed to avoid singularity when used alone.[^R0077]
- The default membrane thickness is 0.0001 m and can be varied over the element.[^R0077]
- Quasi-static structural behaviour omits inertial terms and is more efficient when time variation is slow compared with natural frequencies.[^R0077]

# Related concepts

- [prestress](/process_design_simulation/prestress.md)
- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 672, 677, 678
