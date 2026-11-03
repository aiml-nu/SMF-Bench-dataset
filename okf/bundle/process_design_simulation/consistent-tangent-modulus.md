---
type: Model
title: consistent tangent modulus
description: Tangent stiffness consistent with the integrated stress update, used in implicit finite element equilibrium iterations.
tags: []
sources:
- id: R0288
  resource: /references/R0288.md
  title: Investigation of advanced strain-path dependent material models for sheet metal forming simulations
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Tangent stiffness consistent with the integrated stress update, used in implicit finite element equilibrium iterations.

# Key facts

- The consistent tangent modulus is computed after the stress update and returned to check equilibrium in the finite element solution.[^R0288]
- The convergence rate of Newton-Raphson equilibrium iterations depends on using a consistent tangent modulus derived from the constitutive update equations.[^R0288]

# Equations

- $\Delta\sigma=\mathbf{C}_{cons}:\Delta\varepsilon$ — consistent tangent relation; Delta sigma is Cauchy stress increment, Delta epsilon is strain increment, C_cons is consistent tangent modulus[^R0288]

# Related concepts

- [return mapping algorithm](/process_design_simulation/return-mapping-algorithm.md)
- [implicit return mapping algorithm](/process_design_simulation/implicit-return-mapping-algorithm.md)

[^R0288]: Investigation of advanced strain-path dependent material models for sheet metal forming simulations (2007), p. 13, 39
