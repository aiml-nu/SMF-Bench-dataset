---
type: Model
title: yeoh model
description: Phenomenological hyperelastic model for filled rubber that captures stiffening at large strain.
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

Phenomenological hyperelastic model for filled rubber that captures stiffening at large strain.

# Key facts

- Yeoh's model was proposed to fit filled rubber, where Mooney-Rivlin and Neo-Hookean models were too simple to describe stiffening at large strain.[^R0077]

# Equations

- $W_s=c_1(I_1-3)+c_2(I_1-3)^2+c_3(I_1-3)^3$ — Yeoh strain energy; c1, c2, c3 material constants.[^R0077]

# Related concepts

- [hyperelastic material model](/plasticity/hyperelastic-material-model.md)
- [mooney-rivlin model](/plasticity/mooney-rivlin-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 272
