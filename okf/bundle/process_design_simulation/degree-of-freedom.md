---
type: Property
title: degree of freedom
description: Unknowns in a finite element discretization; the local and global count depends on the number of nodes and the number of components of the unknown field.
tags: []
sources:
- id: R0554
  resource: /references/R0554.md
  title: 'Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Unknowns in a finite element discretization; the local and global count depends on the number of nodes and the number of components of the unknown field.

# Key facts

- For a scalar unknown field the local number of degrees of freedom of an element equals its number of nodes.[^R0554]
- For a two-dimensional vector unknown field the local number of degrees of freedom is twice the number of nodes; for a three-dimensional vector field it is three times the number of nodes.[^R0554]
- The global number of degrees of freedom nD equals nn for a scalar field, 2nn for a two-component vector and 3nn for a three-component vector, where nn is the total number of nodes.[^R0554]
- Degrees of freedom fixed by boundary conditions can be removed from the system, which reduces the order of the stiffness matrix; the basic count keeps both specified and unspecified unknowns.[^R0554]

# Related concepts

- [stiffness matrix](/process_design_simulation/stiffness-matrix.md)
- [finite element method](/process_design_simulation/finite-element-method.md)
- [shape function](/process_design_simulation/shape-function.md)

[^R0554]: Chapter 2: introduction to the finiteelement method - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 28
