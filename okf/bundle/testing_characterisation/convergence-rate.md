---
type: Property
title: convergence rate
description: Rate at which bound gap and error decrease with nominal element size h, commonly reported as order O(h^p) on log-log plots.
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

Rate at which bound gap and error decrease with nominal element size h, commonly reported as order O(h^p) on log-log plots.

# Key facts

- For the holed plate, the bound gap convergence starts below linear O(h) on coarse meshes and approaches O(h^2) on fine meshes.[^R0051]
- For the slotted block the reference gap converged almost linearly, O(h), while the present solution converged at roughly O(h^1.25) on average.[^R0051]

# Related concepts

- [bound gap](/testing_characterisation/bound-gap.md)
- [adaptive refinement](/process_design_simulation/adaptive-refinement.md)
- [uniform refinement](/process_design_simulation/uniform-refinement.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 149, 180
