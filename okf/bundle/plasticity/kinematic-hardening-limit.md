---
type: Property
title: kinematic hardening limit
description: Material constant Xl controlling the amount of yield surface distortion; the distortion grows as the backstress approaches Xl and vanishes as Xl goes to infinity.
tags: []
sources:
- id: R0097
  resource: /references/R0097.md
  title: A plasticity model with yield surface distortion for non proportional loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Material constant Xl controlling the amount of yield surface distortion; the distortion grows as the backstress approaches Xl and vanishes as Xl goes to infinity.

# Key facts

- As Xl tends to infinity the model reduces to the classical von Mises kinematic hardening model.[^R0097]
- For 2024-T4 aluminium the identified Xl is 130 MPa, which is larger than C/alpha = 114.3 MPa, so complete distortion with a locally flat back cannot be reached.[^R0097]
- Xl is identified as the average over steps of the Xl values that best fit the measured yield surfaces.[^R0097]

# Related concepts

- [egg-shaped yield surface](/plasticity/egg-shaped-yield-surface.md)
- [yield surface distortion](/plasticity/yield-surface-distortion.md)
- [back stress](/hardening_microstructure/back-stress.md)

[^R0097]: A plasticity model with yield surface distortion for non proportional loading (2001), p. 7, 8, 11, 12
