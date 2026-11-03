---
type: Equation
title: plane stress constitutive matrix
description: Stress-strain matrix for isotropic linear elastic plane stress, expressed in terms of elastic modulus E and Poisson ratio nu.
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

Stress-strain matrix for isotropic linear elastic plane stress, expressed in terms of elastic modulus E and Poisson ratio nu.

# Key facts

- For isotropic material, E11 = E22 = E/(1 - nu^2), E12 = nu E11, E33 = G = E/(2(1+nu)), and E13 = E23 = 0.[^R0121]
- The Lame constants relate to E and nu by lambda = nu E/((1+nu)(1-2nu)) and mu = G = E/(2(1+nu)); these are used in near-incompressible element formulations such as the B-bar method.[^R0121]

# Equations

- $\mathbf{E}=\frac{E}{1-\nu^2}\begin{bmatrix}1&\nu&0\\ \nu&1&0\\ 0&0&\frac{1-\nu}{2}\end{bmatrix}$ — Plane stress stress-strain matrix for isotropic material with modulus E and Poisson ratio nu[^R0121]

# Related concepts

- [plane stress](/plasticity/plane-stress.md)
- [plane strain](/plasticity/plane-strain.md)
- [lame constants](/plasticity/lame-constants.md)

[^R0121]: The Plane Stress Problem (Chapter 14, Introduction to Finite Element Methods) (), p. 7, 13
