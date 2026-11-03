---
type: Property
title: lame constants
description: Elastic constants lambda and mu, both with dimensions of stress, used in splitting the constitutive law of near-incompressible materials.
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

Elastic constants lambda and mu, both with dimensions of stress, used in splitting the constitutive law of near-incompressible materials.

# Key facts

- Lame constants lambda and mu have the physical dimension of stress and are related to E and nu by lambda = nu E/((1+nu)(1-2nu)) and mu = E/(2(1+nu)).[^R0121]
- Splitting the plane strain stress-strain matrix into mu and lambda parts underlies the B-bar formulation of near-incompressible finite elements.[^R0121]

# Equations

- $\lambda=\frac{\nu E}{(1+\nu)(1-2\nu)},\quad \mu=G=\frac{E}{2(1+\nu)}$ — Lame constants in terms of Young modulus E and Poisson ratio nu[^R0121]

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [finite element stiffness matrix](/process_design_simulation/finite-element-stiffness-matrix.md)

[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 13
