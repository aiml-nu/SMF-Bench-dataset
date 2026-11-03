---
type: Model
title: weight function
description: A crack-geometry-dependent function m(x,a) that maps any crack-face stress distribution to the mode I stress intensity factor; it is independent of the loading.
tags: []
sources:
- id: R0307
  resource: /references/R0307.md
  title: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A crack-geometry-dependent function m(x,a) that maps any crack-face stress distribution to the mode I stress intensity factor; it is independent of the loading.

# Key facts

- The weight function is intrinsic to a specific crack geometry and does not depend on the applied stress distribution; it is available in the literature or computable for a given cracked geometry.[^R0307]
- For a single edge notched specimen, the weight function has a term (1 - a/t) to a power and a bracketed function G(x/a, a/t) that contains a singular factor at the crack tip, which complicates numerical integration.[^R0307]
- The relation between measured displacement and stress intensity factor follows from Castigliano's theorem: the partial derivative of strain energy with respect to a virtual force equals the displacement at that force.[^R0307]

# Equations

- $m(x,a)=\frac{2}{\sqrt{2\pi(1-a/t)}}\cdot\frac{G(x/a,a/t)}{\sqrt{1-x/a}}$ — Single edge notched specimen weight function, where t is specimen thickness, a crack length, x coordinate from the edge in the crack plane, and G a combination of geometric correction functions.[^R0307]

# Related concepts

- [stress intensity factor](/formability_failure/stress-intensity-factor.md)
- [weight function method](/testing_characterisation/weight-function-method.md)
- [singularity removal by change of variables](/process_design_simulation/singularity-removal-by-change-of-variables.md)

[^R0307]: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions (2000), p. 2, 3, 5, 8
