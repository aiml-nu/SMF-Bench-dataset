---
type: Practice
title: nodal constraint
description: Constraint formulation generating one constraint per node with averaged orientation, preferred over elemental constraints where possible to reduce constraint elimination burden.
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

Constraint formulation generating one constraint per node with averaged orientation, preferred over elemental constraints where possible to reduce constraint elimination burden.

# Key facts

- With nodal constraints one constraint is generated per node; with elemental constraints the number of constraints at a node equals the number of connected elements.[^R0077]
- Whenever possible use nodal constraints, since elemental constraints add burden to the constraint elimination algorithm.[^R0077]
- Intersecting symmetry planes in one Symmetry node with nodal constraints give an averaged normal along the common edge, so two separate Symmetry nodes are needed for correct constraints.[^R0077]
- Elemental constraints can cause a boundary to behave as fixed when neighbouring elements have differing normals, which can occur with imported meshes.[^R0077]

# Equations

- $\mathbf{u}\cdot\mathbf{n}=0$ — Symmetry constraint on displacement normal to a boundary; u is the displacement vector and n the unit normal.[^R0077]

# Related concepts

- [symmetry constraint](/process_design_simulation/symmetry-constraint.md)
- [rigid connector](/process_design_simulation/rigid-connector.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 83, 84
