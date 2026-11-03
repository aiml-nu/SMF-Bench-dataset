---
type: Model
title: embedded roughness
description: Modelling approach in which rough interface profiles are embedded in an interface finite element, avoiding explicit discretisation of the rough geometry.
tags: []
sources:
- id: R0024
  resource: /references/R0024.md
  title: A variational method to wear with embedded roughness
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Modelling approach in which rough interface profiles are embedded in an interface finite element, avoiding explicit discretisation of the rough geometry.

# Key facts

- The wear computation and surface geometry update at each timestep are handled inside the interface finite element routine, so no remeshing is needed.[^R0024]

# Related concepts

- [weierstrass mandelbrot roughness](/tribology/weierstrass-mandelbrot-roughness.md)
- [arbitrary lagrangian eulerian method](/process_design_simulation/arbitrary-lagrangian-eulerian-method.md)

[^R0024]: A variational method to wear with embedded roughness (2025), p. 18
