---
type: Property
title: nodal half-bandwidth
description: Maximum node-number gap within an element that determines the bandwidth of the finite element stiffness matrix and hence solver cost.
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

Maximum node-number gap within an element that determines the bandwidth of the finite element stiffness matrix and hence solver cost.

# Key facts

- Small bandwidths are desirable because only lw elements per line need storage for nonsymmetric systems (lb for symmetric), and direct solver time scales roughly with lw^2 or lb^2.[^R0553]
- The total bandwidth equals (2 ln - 1) times the number of unknowns per node, where ln is the nodal half-bandwidth.[^R0553]
- For a rectangular triangular-element mesh with p nodes per row, the thermal half-bandwidth is p+2 and the elasticity half-bandwidth is 2p+4.[^R0553]

# Equations

- $l_n = \max_{e,m,m'} |lg(m,e) - lg(m',e)| + 1$ — Nodal half-bandwidth: maximum difference in global node numbers within any element, plus one.[^R0553]

# Related concepts

- [gaussian elimination](/process_design_simulation/gaussian-elimination.md)
- [cholesky decomposition](/process_design_simulation/cholesky-decomposition.md)

[^R0553]: Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 11, 12
