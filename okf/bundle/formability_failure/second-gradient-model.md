---
type: Model
title: second gradient model
description: One-dimensional necking model whose energy depends on both axial stretch and its gradient, obtained by dimensional reduction of 3D prismatic solids.
tags: []
sources:
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

One-dimensional necking model whose energy depends on both axial stretch and its gradient, obtained by dimensional reduction of 3D prismatic solids.

# Key facts

- The energy functional depends on the axial stretch and its gradient; the gradient coefficient is derived exactly for prismatic solids with arbitrary cross-section and orthotropic material.[^R0336]
- Simple bar models with energy depending on stretch alone give discontinuous solutions past maximum load, so a regularizing gradient term is needed.[^R0336]
- The gradient modulus for an incompressible 2D block is B = h^3 n0 /(12 lambda^5), and for an incompressible circular cylinder of diameter D it is B = pi D^4 n0/(128 lambda^4).[^R0336]
- The Coleman-Newman planar cross-section assumption overestimates the gradient modulus, by about 50 percent for a plane strain block and 80 percent for a circular cylinder at lambda approximately 1.3.[^R0336]

# Equations

- $W=\int_0^L \left[A\,w_0(\lambda)+\frac{B(\lambda)}{2}\left(\frac{d\lambda}{dX}\right)^2\right]dX$ — One-dimensional strain energy; A is undeformed cross-sectional area, w0 energy density per unit volume, lambda axial stretch, X reference axial coordinate, B gradient modulus.[^R0336]
- $B(\lambda)=n_0(\lambda)\frac{\nu_0^2(\lambda)\mu_0^2(\lambda)}{\lambda^3}I$ — Gradient modulus; n0 nominal stress, nu0 tangent Poisson ratio, mu0 transverse stretch, I geometric moment of inertia of the cross-section.[^R0336]

# Related concepts

- [necking](/formability_failure/necking.md)
- [nominal stress](/plasticity/nominal-stress.md)
- [bifurcation](/formability_failure/bifurcation.md)
- [considere criterion](/formability_failure/considere-criterion.md)

[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 1, 2, 10, 11, 12
