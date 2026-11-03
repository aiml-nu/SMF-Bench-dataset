---
type: Phenomenon
title: bifurcation
description: Transition from a uniform deformation state to a non-uniform (necked) solution at a critical stretch in elastic-plastic or hyperelastic solids.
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

Transition from a uniform deformation state to a non-uniform (necked) solution at a critical stretch in elastic-plastic or hyperelastic solids.

# Key facts

- Bifurcation from the uniform state can occur only if the energy density has a maximum nominal stress in plane strain tension.[^R0336]
- For a block with L/h ratio, the critical bifurcation stretch satisfies a relation between the second derivative of energy and the bending-type modulus scaled by (pi h/L)^2; the first bifurcation mode is cos(pi X/L).[^R0336]
- The one-dimensional second-gradient model gives an asymptotically exact bifurcation prediction with true stress at bifurcation equal to Et(1 - gamma^2/3)^-1 where gamma = pi h/(2L), accurate to order gamma^4 compared with the exact 2D result.[^R0336]

# Equations

- $-\frac{d^2 w}{d\lambda^2}(\lambda_c)=\left(\frac{\pi h}{L}\right)^2\frac{1}{12\lambda_c^5}\frac{dw}{d\lambda}(\lambda_c)$ — Bifurcation criterion for a 2D incompressible block; w energy density, lambda_c critical stretch, h thickness, L half-length.[^R0336]

# Related concepts

- [necking](/formability_failure/necking.md)
- [considere criterion](/formability_failure/considere-criterion.md)
- [second gradient model](/formability_failure/second-gradient-model.md)

[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 13, 14
