---
type: Model
title: plasticity model
description: A mathematical model of material behavior beyond linear elasticity, built by defining a yield threshold and the post-yield response.
tags: []
sources:
- id: R0037
  resource: /references/R0037.md
  title: Yield Surface (Metal Plasticity - Lesson 2)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A mathematical model of material behavior beyond linear elasticity, built by defining a yield threshold and the post-yield response.

# Key facts

- A plasticity model is defined by first setting the yield threshold and then specifying the material behavior after yield, which can be a straight line with a different tangent, piecewise linear segments, or high-order nonlinear functions depending on accuracy needs.[^R0037]
- Material data from a uniaxial tensile test are commonly fitted to a mathematical model for use in solid mechanics analysis; linear elasticity is used where the stress-strain curve is nearly straight, characterized by Young's modulus.[^R0037]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)
- [young's modulus](/plasticity/young-s-modulus.md)

[^R0037]: Yield Surface (Metal Plasticity - Lesson 2) (2019), p. 2, 3
