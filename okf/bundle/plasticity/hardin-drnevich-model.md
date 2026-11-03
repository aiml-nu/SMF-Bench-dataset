---
type: Model
title: hardin-drnevich model
description: Hyperbolic soil model used for stiffness reduction in earthquake and soil dynamics problems.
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

Hyperbolic soil model used for stiffness reduction in earthquake and soil dynamics problems.

# Key facts

- The Hardin-Drnevich model is a hyperbolic soil model with exponent n equal to 1, defined by initial shear modulus G and reference shear strain gamma_ref.[^R0077]
- Shear stress is bounded by tau_max = G gamma_ref as shear strain increases.[^R0077]

# Equations

- $G_s=\frac{G}{1+\gamma/\gamma_{ref}}$ — Hardin-Drnevich secant shear modulus; G initial shear modulus, gamma shear strain[^R0077]

# Related concepts

- [nonlinear elastic material](/plasticity/nonlinear-elastic-material.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 250
