---
type: Property
title: green strain tensor
description: Objective strain measure defined from the deformation gradient, used in finite deformation FE formulations; invariant under rigid body rotation.
tags: []
sources:
- id: R0322
  resource: /references/R0322.md
  title: 'Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Objective strain measure defined from the deformation gradient, used in finite deformation FE formulations; invariant under rigid body rotation.

# Key facts

- Green's strain tensor is E = (F^T F - I)/2, derived from the difference of squared neighbouring line element lengths in current and reference configurations.[^R0322]
- Green's strain tensor is objective because it remains constant under a rigid body rotation.[^R0322]

# Equations

- $E = \frac{1}{2}(F^{T}\cdot F - I)$ — Green strain tensor; F is the deformation gradient, I the identity tensor[^R0322]

# Related concepts

- [deformation gradient](/plasticity/deformation-gradient.md)

[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 18
