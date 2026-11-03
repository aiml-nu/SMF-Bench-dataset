---
type: Property
title: residual force indicator
description: Measure of equilibrium violation of the element stress tractions across element edges, used to assess the lower bound stress field.
tags: []
sources:
- id: R0051
  resource: /references/R0051.md
  title: 'Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Measure of equilibrium violation of the element stress tractions across element edges, used to assess the lower bound stress field.

# Key facts

- For a linear triangular element the residual force vector is computed from the constant traction the adjacent elements exert on each of the three edges.[^R0051]
- Average and maximum residual force indicators are defined over all m elements of the mesh as measures of the global equilibrium error.[^R0051]

# Equations

- $-\operatorname{div}\sigma=0 \text{ in } A,\quad \sigma n=t \text{ on } S$ — Equilibrium conditions for a body with no body forces; sigma is the stress tensor, n the normal, t the applied traction, A the body region, S its surface.[^R0051]

# Related concepts

- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [flux equilibration](/process_design_simulation/flux-equilibration.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 215, 216, 217, 218
