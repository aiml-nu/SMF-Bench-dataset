---
type: Operation
title: flux equilibration
description: Procedure (Ladeveze constant flux equilibration) producing stress fluxes on element faces that satisfy equilibrium within each element and continuity between neighbouring elements, used to build lower bounds.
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

Procedure (Ladeveze constant flux equilibration) producing stress fluxes on element faces that satisfy equilibrium within each element and continuity between neighbouring elements, used to build lower bounds.

# Key facts

- Equilibrated fluxes give stress distributions on inter-element faces that satisfy local equilibrium and point-wise continuity, so each element can be isolated as a local problem.[^R0051]
- Only equilibrated flux distributions are used as loads on the isolated element; no reaction forces are introduced for internal or boundary elements.[^R0051]
- Flux equilibration uses the data from the upper bound finite element procedure to produce stresses along inter-element edges that satisfy local equilibrium and continuity.[^R0051]

# Related concepts

- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [limit load multiplier](/process_design_simulation/limit-load-multiplier.md)
- [residual force indicator](/quality_defects/residual-force-indicator.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 118, 122, 123, 205
