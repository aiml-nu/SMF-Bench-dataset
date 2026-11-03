---
type: Operation
title: adaptive refinement
description: Finite element mesh refinement driven by local plastic dissipation or bound gap contributions, concentrating elements in high plastic zones and slip-line regions.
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

Finite element mesh refinement driven by local plastic dissipation or bound gap contributions, concentrating elements in high plastic zones and slip-line regions.

# Key facts

- Adaptive refinement concentrates elements along zones of high plastic dissipation and near slip-lines, reducing the number of unknowns compared with uniform refinement for the same bound accuracy.[^R0051]
- For the square plate with hole d/L=0.2, the adaptive mesh reached a true error of 0.1% with 16706 elements versus 73728 elements for uniform refinement giving 0.05%.[^R0051]
- A refinement parameter k=0.005 was used for the tapered cantilever beam and k=0.01 for the holed plate.[^R0051]

# Related concepts

- [bound gap](/testing_characterisation/bound-gap.md)
- [convergence rate](/testing_characterisation/convergence-rate.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 145, 146, 147, 148, 160, 174
