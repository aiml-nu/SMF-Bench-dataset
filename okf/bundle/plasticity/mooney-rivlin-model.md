---
type: Model
title: mooney-rivlin model
description: Polynomial hyperelastic model in the invariants of the right Cauchy-Green tensor, for rubber-like materials.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Polynomial hyperelastic model in the invariants of the right Cauchy-Green tensor, for rubber-like materials.

# Key facts

- Rivlin and Saunders proposed the polynomial expansion of the first two invariants for rubber-based materials at small deformations.[^R0077]
- The first-order approximation of the polynomial model recovers the two-parameter Mooney-Rivlin model.[^R0077]

# Equations

- $W_s=C_{10}(I_1-3)+C_{01}(I_2-3)$ — Two-parameter Mooney-Rivlin strain energy; C10, C01 material constants.[^R0077]

# Related concepts

- [hyperelastic material model](/plasticity/hyperelastic-material-model.md)
- [yeoh model](/plasticity/yeoh-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 270, 271
