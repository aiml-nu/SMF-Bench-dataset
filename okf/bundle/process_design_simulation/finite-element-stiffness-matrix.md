---
type: Equation
title: finite element stiffness matrix
description: Element stiffness matrix for a plane stress finite element, obtained by integrating B transpose E B over the element area weighted by thickness.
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

Element stiffness matrix for a plane stress finite element, obtained by integrating B transpose E B over the element area weighted by thickness.

# Key facts

- The element stiffness matrix is computed by integrating the transpose of the strain-displacement matrix times the stress-strain matrix times the strain-displacement matrix over the element area, weighted by thickness.[^R0121]
- A plane stress element with n nodes has 2n degrees of freedom and a strain-displacement matrix B of size 3 by 2n.[^R0121]

# Equations

- $\mathbf{K}^e=\int_{\Omega^e} h\,\mathbf{B}^T\mathbf{E}\mathbf{B}\,d\Omega$ — Element stiffness matrix; B strain-displacement matrix, E stress-strain matrix, h thickness[^R0121]
- $\mathbf{f}^e=\int_{\Omega^e} h\,\mathbf{N}^T\mathbf{b}\,d\Omega+\int_{\Gamma^e} h\,\mathbf{N}^T\hat{\mathbf{t}}\,d\Gamma$ — Consistent element nodal force vector from body forces b and boundary tractions t-hat; N shape function matrix[^R0121]

# Related concepts

- [total potential energy](/process_design_simulation/total-potential-energy.md)
- [plane stress](/plasticity/plane-stress.md)
- [shape function](/process_design_simulation/shape-function.md)

[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 10, 11, 12
