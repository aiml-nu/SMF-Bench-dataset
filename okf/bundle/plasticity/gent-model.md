---
type: Model
title: gent model
description: Two-parameter hyperelastic model with limiting chain extensibility.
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

Two-parameter hyperelastic model with limiting chain extensibility.

# Key facts

- The Gent model uses two parameters, shear modulus mu and limiting value jm of I1-3, and is classed as a generalized Neo-Hookean model.[^R0077]
- The Gent strain energy tends to the incompressible Neo-Hookean energy as jm tends to infinity.[^R0077]

# Equations

- $W_s=-\frac{\mu}{2}j_m\log\left(1-\frac{I_1-3}{j_m}\right)$ — Gent strain energy; mu shear modulus, jm limiting value of I1-3.[^R0077]

# Related concepts

- [hyperelastic material model](/plasticity/hyperelastic-material-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 276
