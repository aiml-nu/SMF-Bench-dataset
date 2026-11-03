---
type: Model
title: isoparametric element
description: Finite element formulation in which the same shape functions interpolate both the physical coordinates and the unknown field, using a reference (local) element mapped to each distorted physical element.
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

Finite element formulation in which the same shape functions interpolate both the physical coordinates and the unknown field, using a reference (local) element mapped to each distorted physical element.

# Key facts

- Isoparametric elements are important when elements are distorted, since shape functions cannot easily be expressed in physical coordinates; this is always the case in metal-forming simulation where large deformation of the initial mesh cannot be avoided.[^R0553]
- The mapping between physical and reference coordinates uses the same shape functions as the unknown interpolation, so the geometry and field are interpolated consistently.[^R0553]
- For linear shape functions (two-node segment, three-node triangle, four-node tetrahedron) the local shape functions after eliminating the local coordinate are identical to those defined directly in physical coordinates; this is not true for most other elements.[^R0553]
- Derivatives of shape functions with respect to physical coordinates are obtained via the chain rule using the Jacobian matrix A = dx/dxi and its inverse B = A^-1.[^R0553]

# Equations

- $x = \sum_m X^e_m N^0_m(\xi), \quad \bar{u} = \sum_m U^e_m N^0_m(\xi)$ — Isoparametric mapping of physical position x and displacement u using reference shape functions N^0_m, nodal positions X^e_m and nodal unknowns U^e_m of element e.[^R0553]
- $A_{ij} = \partial x_i / \partial \xi_j, \quad B = A^{-1} = \partial \xi / \partial x$ — Jacobian matrix of the mapping and its inverse used to convert derivatives to physical coordinates.[^R0553]

[^R0553]: Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 1, 2, 3, 5, 6
