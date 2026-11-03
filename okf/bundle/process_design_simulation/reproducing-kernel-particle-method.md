---
type: Operation
title: reproducing kernel particle method
description: Meshfree approximation built with a modified kernel that reproduces polynomials up to a chosen order, allowing customizable completeness and accurate large-deformation analysis.
tags: []
sources:
- id: R0153
  resource: /references/R0153.md
  title: Die shape design optimization of sheet metal stamping process using meshfree method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Meshfree approximation built with a modified kernel that reproduces polynomials up to a chosen order, allowing customizable completeness and accurate large-deformation analysis.

# Key facts

- The kernel is constructed by enforcing reproducing conditions so the kernel displacement estimate exactly reproduces polynomials up to a certain degree.[^R0153]
- Imposing essential boundary conditions is more difficult in meshfree methods than in finite elements, which raises analysis cost.[^R0153]

# Related concepts

- [meshfree method](/process_design_simulation/meshfree-method.md)
- [elastoplasticity finite deformation](/plasticity/elastoplasticity-finite-deformation.md)

[^R0153]: Die shape design optimization of sheet metal stamping process using meshfree method (2001), p. 3, 4, 15
