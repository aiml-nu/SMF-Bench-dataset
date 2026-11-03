---
type: Operation
title: cholesky decomposition
description: Factorization of a symmetric positive definite stiffness matrix into a lower triangular matrix times its transpose, about twice as efficient as Gaussian elimination for banded systems.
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

Factorization of a symmetric positive definite stiffness matrix into a lower triangular matrix times its transpose, about twice as efficient as Gaussian elimination for banded systems.

# Key facts

- The Cholesky method requires about one half n lb^2 additions and multiplications, half the cost of classical Gaussian elimination for symmetric banded systems.[^R0553]
- The matrix must be symmetric and positive definite, which typically holds when the stiffness matrix derives from an energy functional without zero-energy modes.[^R0553]

# Equations

- $K = L L^T$ — Cholesky factorization of K into lower triangular L and its transpose.[^R0553]

# Related concepts

- [gaussian elimination](/process_design_simulation/gaussian-elimination.md)
- [nodal half-bandwidth](/process_design_simulation/nodal-half-bandwidth.md)

[^R0553]: Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 14, 15, 16
