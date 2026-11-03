---
type: Property
title: limit load multiplier
description: Scalar factor on the applied load at which a rigid-plastic body collapses; bracketed from above and below by upper and lower bound solutions.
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

Scalar factor on the applied load at which a rigid-plastic body collapses; bracketed from above and below by upper and lower bound solutions.

# Key facts

- The true collapse multiplier lies between the lower bound and upper bound values, which converge toward it as the mesh is refined.[^R0051]
- Analyses are implemented for a Von Mises rigid-plastic material in plane stress using constant-strain three-noded triangles.[^R0051]

# Related concepts

- [upper bound theorem](/process_design_simulation/upper-bound-theorem.md)
- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 104, 105, 115, 116, 127
