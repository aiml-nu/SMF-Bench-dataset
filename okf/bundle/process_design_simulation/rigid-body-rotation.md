---
type: Property
title: rigid body rotation
description: Rotational degrees of freedom of a rigid domain; in 3D a quaternion avoids singularities of three-angle parameterisations.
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

Rotational degrees of freedom of a rigid domain; in 3D a quaternion avoids singularities of three-angle parameterisations.

# Key facts

- Three rotation parameters have singular angle sets for finite rotations, so a four-parameter quaternion is used in 3D, with the constraint a^2+b^2+c^2+d^2=1.[^R0077]

# Related concepts

- [rigid domain](/process_design_simulation/rigid-domain.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 350
