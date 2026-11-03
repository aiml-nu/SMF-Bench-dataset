---
type: Operation
title: gaussian quadrature
description: Numerical integration method that approximates integrals as weighted sums at optimal interior points, exact for polynomials up to degree 2p-1 with p points.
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

Numerical integration method that approximates integrals as weighted sums at optimal interior points, exact for polynomials up to degree 2p-1 with p points.

# Key facts

- A p-point Gauss rule integrates exactly any polynomial of degree 2p-1; for other functions the integration is approximate.[^R0553]
- The one-point rule on the reference interval [-1,1] uses weight 2 at xi = 0; the two-point rule uses unit weights at xi = plus and minus 1/sqrt(3).[^R0553]
- Two-dimensional and three-dimensional integrals over a square or cube reference element are evaluated as tensor products of one-dimensional Gauss rules; triangles and tetrahedra use special symmetric formulas.[^R0553]

# Equations

- $I_e \cong \sum_{k=1}^{p} h_k f(x_k)$ — Gauss quadrature approximation of the integral with weights h_k at points x_k.[^R0553]
- $\int_{\Omega^0} f[x(\xi)] \det(\partial x/\partial \xi)\, d\Omega^0$ — Change of variables from physical element to reference element, where det(dx/dxi) is the Jacobian determinant.[^R0553]

# Related concepts

- [isoparametric element](/process_design_simulation/isoparametric-element.md)

[^R0553]: Chapter 3: finite elements for large deformation - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 7, 8, 9, 10
