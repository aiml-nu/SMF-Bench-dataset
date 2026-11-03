---
type: Operation
title: flux equilibration method
description: Procedure to recover inter-element tractions that are in equilibrium with external forces so that a statically admissible stress field can be built for the lower bound.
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

Procedure to recover inter-element tractions that are in equilibrium with external forces so that a statically admissible stress field can be built for the lower bound.

# Key facts

- The flux equilibration technique, originally proposed by Ladeveze and Leguillon, is used to obtain a continuous stress distribution along inter-element edges from the upper bound stresses.[^R0051]
- Stresses from the upper bound solution are generally not in equilibrium and are balanced by the flux equilibration procedure to give a lower bound.[^R0051]
- Equilibrated edge tractions are obtained by solving, for each internal node, one equilibrium equation per element sharing the node, giving a singular system solved by singular value decomposition.[^R0051]
- Each element must have zero residual force, so the equilibration uses element-wise balance of the stress with body and surface loads.[^R0051]

# Equations

- $\int_{\partial V_e} \mathbf{q}\,N^a\,dS = Q^e(a)$ — Equilibrium of edge tractions q with shape function N^a of node a; Q^e(a) is the body and stress residual term of element e.[^R0051]

# Related concepts

- [lower bound theorem](/process_design_simulation/lower-bound-theorem.md)
- [adaptive mesh refinement](/process_design_simulation/adaptive-mesh-refinement.md)
- [statically admissible stress field](/plasticity/statically-admissible-stress-field.md)
- [residual error estimator](/testing_characterisation/residual-error-estimator.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 6, 10, 98, 99, 111
