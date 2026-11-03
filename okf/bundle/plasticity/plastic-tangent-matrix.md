---
type: Property
title: plastic tangent matrix
description: Element tangent stiffness from the fourth-order plastic constitutive tensor, assembled into the global tangent matrix for Newton iteration.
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

Element tangent stiffness from the fourth-order plastic constitutive tensor, assembled into the global tangent matrix for Newton iteration.

# Key facts

- The element constitutive matrix is computed by integrating the material matrix over element volume, and the global matrix is assembled node-to-node.[^R0051]

# Equations

- $K_{ab}^e=\int_{V_e} B_a^T D_p B_b\,dV$ — Element tangent block between nodes a and b; B is the strain-rate displacement matrix, D_p the plane plastic material matrix.[^R0051]

# Related concepts

- [newton-raphson method](/process_design_simulation/newton-raphson-method.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0051]: Limit state analysis: Adaptive finite element upper and lower bound approach to the evaluation of the limit load of a Von Mises rigid-plastic material body in plane stress (2005), p. 66, 70
