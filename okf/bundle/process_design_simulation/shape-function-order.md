---
type: Practice
title: shape function order
description: Choice of element interpolation order in structural FE models, trading accuracy of stresses against model size.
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

Choice of element interpolation order in structural FE models, trading accuracy of stresses against model size.

# Key facts

- Second-order shape functions are the default in most structural interfaces because strains, being derivatives of displacement, are one order less accurate than displacements.[^R0077]
- First-order shape functions in solid mechanics give an overly stiff solution unless a very fine mesh is used, especially for triangular and tetrahedral elements.[^R0077]
- Linear shape functions may be justified when only stiffness rather than stress is needed.[^R0077]

# Related concepts

- [serendipity shape function](/process_design_simulation/serendipity-shape-function.md)
- [lagrange shape function](/process_design_simulation/lagrange-shape-function.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 61
