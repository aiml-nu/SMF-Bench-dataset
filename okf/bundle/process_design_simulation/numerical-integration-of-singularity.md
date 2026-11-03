---
type: Operation
title: numerical integration of singularity
description: Strategies for handling singular integrands in weight function integration, including splitting the interval with a special closed-form near-tip formula and change of variables.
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

Strategies for handling singular integrands in weight function integration, including splitting the interval with a special closed-form near-tip formula and change of variables.

# Key facts

- One approach splits the crack length into a near-tip subinterval within 5% of crack length using a special closed-form integration formula and a remaining 95% using regular quadrature.[^R0307]
- Gauss-Chebyshev quadrature converged even slightly slower than Gauss-Legendre for the same problem.[^R0307]

# Related concepts

- [singularity removal by change of variables](/process_design_simulation/singularity-removal-by-change-of-variables.md)
- [weight function method](/testing_characterisation/weight-function-method.md)
- [Gauss-Legendre quadrature](/process_design_simulation/gauss-legendre-quadrature.md)

[^R0307]: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions (2000), p. 8
