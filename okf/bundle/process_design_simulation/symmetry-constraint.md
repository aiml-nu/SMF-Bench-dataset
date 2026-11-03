---
type: Practice
title: symmetry constraint
description: Use of geometric and load symmetry to reduce model size, applying symmetry or antisymmetry constraints on symmetry planes.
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

Use of geometric and load symmetry to reduce model size, applying symmetry or antisymmetry constraints on symmetry planes.

# Key facts

- For a geometry with two symmetry planes, a quarter of the geometry can be modeled by applying Symmetry to the two selected surfaces.[^R0077]
- When modeling half the geometry, the mid-plane constraint is Antisymmetry for antisymmetric loading and Symmetry for symmetric loading.[^R0077]
- In an eigenfrequency or buckling analysis the eigenmodes may be non-symmetric even when the structure is symmetric.[^R0077]
- An axisymmetric model requires that all loads and constraints be the same around the circumference.[^R0077]

# Related concepts

- [nodal constraint](/process_design_simulation/nodal-constraint.md)
- [rigid body mode](/process_design_simulation/rigid-body-mode.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 81, 82
