---
type: Equation
title: strain displacement matrix
description: Matrix B relating element nodal displacements to strains, computed as the symmetric gradient operator applied to shape functions.
tags: []
sources:
- id: R0121
  resource: /references/R0121.md
  title: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Matrix B relating element nodal displacements to strains, computed as the symmetric gradient operator applied to shape functions.

# Key facts

- For an element with 6 nodes, the strain-displacement matrix B has size 3 by 12.[^R0121]

# Equations

- $\mathbf{e}=\mathbf{B}\mathbf{u}^e,\quad \mathbf{B}=\mathbf{D}\mathbf{N}$ — Strain vector from nodal displacements; D symmetric-gradient operator, N shape function matrix[^R0121]

# Related concepts

- [shape function](/process_design_simulation/shape-function.md)
- [finite element stiffness matrix](/process_design_simulation/finite-element-stiffness-matrix.md)

[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 11
