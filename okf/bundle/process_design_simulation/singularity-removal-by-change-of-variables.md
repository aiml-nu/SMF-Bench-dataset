---
type: Operation
title: singularity removal by change of variables
description: A numerical technique that removes an inverse square root singularity at a crack tip via a change of variable so that a single Gauss quadrature interval converges quickly and accurately.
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

A numerical technique that removes an inverse square root singularity at a crack tip via a change of variable so that a single Gauss quadrature interval converges quickly and accurately.

# Key facts

- Gauss-Legendre quadrature with subdivisions converges slowly when integrating weight functions with a crack-tip singularity; the integral took hours on a workstation.[^R0307]
- Removing an inverse square root singularity by change of variables allows accurate results with a single integration interval, with no need to split the interval into singular and nonsingular parts.[^R0307]
- In a test integral, direct Gauss-Legendre quadrature with a 5th degree polynomial gave about 6% error, while the change-of-variable form was accurate to about 9x10^-8 with the same scheme.[^R0307]

# Related concepts

- [weight function](/formability_failure/weight-function.md)
- [numerical integration of singularity](/process_design_simulation/numerical-integration-of-singularity.md)
- [Gauss-Legendre quadrature](/process_design_simulation/gauss-legendre-quadrature.md)

[^R0307]: Measurement of Residual Stresses Using Fracture Mechanics Weight Functions (2000), p. 7, 8, 9
