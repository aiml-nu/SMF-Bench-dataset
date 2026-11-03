---
type: Model
title: closure approximation
description: Approximation of the fourth-order tensor B in the structure tensor evolution equation using lower-order tensors, needed to obtain a closed set of equations.
tags: []
sources:
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Approximation of the fourth-order tensor B in the structure tensor evolution equation using lower-order tensors, needed to obtain a closed set of equations.

# Key facts

- The evolution equation for a second-order structure tensor contains a fourth-order tensor, so a closure approximation is required to close the system.[^R0105]
- The linear closure is exact for completely random fibre orientation, while the quadratic closure is exact for perfect uniaxial alignment; a hybrid combination covers the full range.[^R0105]
- The hybrid closure weights linear and quadratic closures by one minus f, where f is a generalised Herman orientation factor equal to 0 for random and 1 for perfectly aligned orientation.[^R0105]

# Equations

- $\bar{B}_{ijkl}=(1-f)\hat{B}_{ijkl}+\tilde{B}_{ijkl}$ — Hybrid closure: linear closure B-hat and quadratic closure B-tilde blended by orientation factor f.[^R0105]
- $f=\tfrac{3}{2}a_{ij}a_{ji}-\tfrac{1}{2}$ — Orientation factor from the structure tensor invariant; zero for random and unity for perfect alignment.[^R0105]
- $\tilde{B}_{ijkl}=a_{ij}a_{kl}$ — Quadratic closure approximation of the fourth-order tensor from products of the structure tensor.[^R0105]

# Related concepts

- [structure tensor](/hardening_microstructure/structure-tensor.md)
- [texture](/hardening_microstructure/texture.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 29, 30
