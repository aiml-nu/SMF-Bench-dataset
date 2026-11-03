---
type: Model
title: anti-plane strain
description: Elasticity theory in which deformation is only out-of-plane, with the displacement w depending on x and y only and in-plane displacements zero.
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

Elasticity theory in which deformation is only out-of-plane, with the displacement w depending on x and y only and in-plane displacements zero.

# Key facts

- Anti-plane strain assumes an out-of-plane displacement field w(x,y) with in-plane displacements u and v equal to zero.[^R0119]
- In anti-plane strain the only nonzero stresses are the out-of-plane shear stresses tau_zx and tau_zy, and the governing equation is the Laplace-type equation for w.[^R0119]

# Equations

- $G\nabla^2 w = 0$ — Governing equation of anti-plane strain, where G is shear modulus and w is out-of-plane displacement.[^R0119]

# Related concepts

- [plane strain](/plasticity/plane-strain.md)
- [airy stress function](/process_design_simulation/airy-stress-function.md)

[^R0119]: Two-Dimensional Formulation (plane strain/plane stress) (), p. 10
