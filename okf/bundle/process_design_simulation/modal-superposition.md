---
type: Operation
title: modal superposition
description: Reduced dynamic solution method that expresses displacement as a combination of selected eigenmodes, making forced response of large models much faster.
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

Reduced dynamic solution method that expresses displacement as a combination of selected eigenmodes, making forced response of large models much faster.

# Key facts

- Modal superposition requires a linear analysis, no nonzero prescribed displacements, and load frequency content small relative to the model eigenfrequencies, which excludes wave and shock problems.[^R0077]
- As a rule of thumb, eigenmodes up to approximately twice the highest excitation frequency should be included.[^R0077]
- Modal superposition places no restriction on damping type, although for general damping it is recommended to base the modal solution on the undamped eigenproblem.[^R0077]

# Related concepts

- [eigenfrequency analysis](/process_design_simulation/eigenfrequency-analysis.md)
- [mass participation factor](/process_design_simulation/mass-participation-factor.md)
- [reduced-order model](/process_design_simulation/reduced-order-model.md)
- [harmonic perturbation](/process_design_simulation/harmonic-perturbation.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 44, 45
