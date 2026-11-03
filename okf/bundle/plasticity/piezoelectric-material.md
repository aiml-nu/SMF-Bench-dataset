---
type: Material
title: piezoelectric material
description: Material node defining elasticity, coupling and permittivity matrices for piezoelectric coupling in stress-charge or strain-charge form.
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

Material node defining elasticity, coupling and permittivity matrices for piezoelectric coupling in stress-charge or strain-charge form.

# Key facts

- Piezoelectric material properties are given either in stress-charge form (elasticity matrix and coupling matrix) or strain-charge form (compliance matrix and coupling matrix).[^R0077]
- Without an active piezoelectric coupling node the material behaves like a linear elastic material and the piezoelectric effect is omitted.[^R0077]

# Related concepts

- [linear elastic material](/plasticity/linear-elastic-material.md)
- [mechanical damping](/rate_temperature/mechanical-damping.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 446
