---
type: Equation
title: factor of safety
description: Divides the criterion result by a safety factor so that the allowable stress is reduced; default values of 1.5 or 2 are often used.
tags: []
sources:
- id: R0061
  resource: /references/R0061.md
  title: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Divides the criterion result by a safety factor so that the allowable stress is reduced; default values of 1.5 or 2 are often used.

# Key facts

- The safety factor is applied by dividing the criterion result by Sf, with a default often set to 1.5 or 2 that users can adjust for their application.[^R0061]
- In the reported case study, stress data were checked with a factor of safety of 2, and a factor of 5 caused the von Mises envelope to be breached, indicating failure.[^R0061]

# Equations

- $\frac{\sigma_x}{S_f}$ — Criterion result σx divided by safety factor Sf[^R0061]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)

[^R0061]: Analysis Tool of Failure Criteria Validation Using Experimental Data in Engineering Material Safety Assessment (2025), p. 10, 15, 21, 22
