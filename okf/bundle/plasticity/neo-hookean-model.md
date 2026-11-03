---
type: Model
title: neo-hookean model
description: Simplest hyperelastic model with strain energy depending on first invariant and volume ratio.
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

Simplest hyperelastic model with strain energy depending on first invariant and volume ratio.

# Key facts

- Neo-Hookean strain energy uses Lame coefficients lambda and mu and depends on the elastic volume ratio and first invariant of the elastic right Cauchy-Green tensor.[^R0077]
- The Neo-Hookean model fits well at moderate strains but fails at high strains, motivating the Ogden model.[^R0077]

# Equations

- $W_s=\frac{1}{2}\mu(I_1-3)-\mu\ln J_{el}+\frac{1}{2}\lambda(\ln J_{el})^2$ — Compressible Neo-Hookean strain energy; mu shear modulus, lambda Lame coefficient, I1 first invariant, Jel volume ratio.[^R0077]

# Related concepts

- [hyperelastic material model](/plasticity/hyperelastic-material-model.md)
- [ogden model](/plasticity/ogden-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 269, 273
