---
type: Model
title: conservative body force
description: A body force field that is the gradient of a scalar potential and is therefore irrotational, simplifying plane elasticity formulations.
tags: []
sources:
- id: R0119
  resource: /references/R0119.md
  title: Two-Dimensional Formulation (plane strain/plane stress)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A body force field that is the gradient of a scalar potential and is therefore irrotational, simplifying plane elasticity formulations.

# Key facts

- A force field that can be written as the gradient of a scalar potential V is conservative and must be irrotational (zero curl), which serves as the constraint condition.[^R0119]
- Gravitational loading is conservative with potential V = g y, and inertial forces from a constant angular velocity are conservative.[^R0119]
- Inertial forces due to rigid-body accelerations are conservative only if the angular velocity is constant.[^R0119]

# Equations

- $F_i = -\partial V/\partial x_i$ — Body force components F_i derived from scalar potential V; sign convention as used in the conservative force definition.[^R0119]

# Related concepts

- [airy stress function](/process_design_simulation/airy-stress-function.md)

[^R0119]: Two-Dimensional Formulation (plane strain/plane stress) (), p. 23, 24
