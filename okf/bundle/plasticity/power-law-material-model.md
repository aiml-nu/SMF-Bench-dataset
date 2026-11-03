---
type: Model
title: power law material model
description: Nonlinear elastic shear model with secant shear modulus following a power of shear strain; the exponent sets dilatant, linear, or pseudoplastic behaviour.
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

Nonlinear elastic shear model with secant shear modulus following a power of shear strain; the exponent sets dilatant, linear, or pseudoplastic behaviour.

# Key facts

- For n greater than 1 the material is dilatant (shear-thickening); n equal to 1 is linear elastic; 0 < n < 1 is pseudoplastic (shear-thinning); n equal to 0 is perfectly plastic.[^R0077]

# Equations

- $\tau=G_0\gamma_{ref}\left(\frac{\gamma}{\gamma_{ref}}\right)^{n}$ — Power law shear stress; G0 initial shear modulus, gamma_ref reference shear strain, n strain exponent[^R0077]

# Related concepts

- [nonlinear elastic material](/plasticity/nonlinear-elastic-material.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 248
