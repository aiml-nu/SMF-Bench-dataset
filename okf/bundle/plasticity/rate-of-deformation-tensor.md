---
type: Property
title: rate of deformation tensor
description: Symmetric part of the velocity gradient, used as the objective strain rate measure in elastic-plastic and rigid-plastic laws; the skew part is the spin tensor.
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

Symmetric part of the velocity gradient, used as the objective strain rate measure in elastic-plastic and rigid-plastic laws; the skew part is the spin tensor.

# Key facts

- The rate of deformation tensor is the symmetric part of the velocity gradient; for small deformations it equals the time derivative of the strain tensor.[^R0322]
- The spin tensor is the skew-symmetric part of the velocity gradient and represents rigid body rotation; a zero rate of deformation implies rigid body motion.[^R0322]

# Equations

- $d_{ij} = \frac{1}{2}\left(\frac{\partial v_i}{\partial x_j}+\frac{\partial v_j}{\partial x_i}\right)$ — rate of deformation components; v velocity, x position[^R0322]

# Related concepts

- [associated flow rule](/plasticity/associated-flow-rule.md)

[^R0322]: Sheet Metal Forming Processes: Constitutive Modelling and Numerical Simulation (front matter and part of Chapter 1) (2010), p. 19
