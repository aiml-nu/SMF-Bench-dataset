---
type: Model
title: constant strain triangle
description: Simplest triangular finite element with linear displacement field, giving constant strain and stress within each element.
tags: []
sources:
- id: R0118
  resource: /references/R0118.md
  title: Plane stress and plane strain (Chapter 4)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simplest triangular finite element with linear displacement field, giving constant strain and stress within each element.

# Key facts

- Displacements vary linearly within a three-node triangle, which guarantees continuity of displacement across element sides when nodal displacements are shared.[^R0118]
- Stresses are constant within each triangle and are usually assigned to the element centroid; nodal stresses can be obtained by averaging neighbouring elements, which is accurate at internal nodes but less so at external faces.[^R0118]
- Total body forces are distributed equally to the three nodes of a triangle.[^R0118]

# Equations

- $K^e=\int B^T D B\, t\, dx\,dy = B^T D B\, t A$ — Element stiffness matrix for a constant-strain triangle; B strain-displacement matrix, D elasticity matrix, t thickness, A triangle area.[^R0118]

# Related concepts

- [finite element method](/process_design_simulation/finite-element-method.md)
- [stiffness matrix](/process_design_simulation/stiffness-matrix.md)
- [stress concentration](/formability_failure/stress-concentration.md)

[^R0118]: Plane stress and plane strain (Chapter 4) (2000), p. 2, 3, 9, 10, 11, 12
