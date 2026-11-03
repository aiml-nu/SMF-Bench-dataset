---
type: Operation
title: gaussian elimination
description: Direct method for solving banded linear systems by triangulating the stiffness matrix and back-substituting, costing about n lb^2 operations.
tags: []
sources:
- id: R0553
  resource: /references/R0553.md
  title: 'Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Direct method for solving banded linear systems by triangulating the stiffness matrix and back-substituting, costing about n lb^2 operations.

# Key facts

- Triangulation of a banded stiffness matrix of dimension n and half-bandwidth lb requires approximately n lb^2 additions and multiplications.[^R0553]
- Back-substitution for the upper triangular banded system requires about n lb operations, which is second order compared with triangulation for large bandwidth.[^R0553]

# Related concepts

- [nodal half-bandwidth](/process_design_simulation/nodal-half-bandwidth.md)
- [cholesky decomposition](/process_design_simulation/cholesky-decomposition.md)

[^R0553]: Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 13, 14
