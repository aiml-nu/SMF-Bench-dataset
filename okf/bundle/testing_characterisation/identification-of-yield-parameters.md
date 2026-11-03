---
type: Operation
title: identification of yield parameters
description: Fitting the parameters of an anisotropic yield criterion to measured yield stresses and r-values by minimising an error function, instead of solving the nonlinear system exactly.
tags: []
sources:
- id: R0042
  resource: /references/R0042.md
  title: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fitting the parameters of an anisotropic yield criterion to measured yield stresses and r-values by minimising an error function, instead of solving the nonlinear system exactly.

# Key facts

- Solving the seven nonlinear equations exactly is difficult because the system has multiple solutions, so the parameters are instead found by minimising an error function.[^R0042]
- The minimisation uses the Nelder-Mead downhill simplex method, which needs no gradients, implemented in C.[^R0042]
- Identified parameters reproduce the measured yield stresses and r-values reasonably well, with the test data taken from Kuwabara et al.[^R0042]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [r-value](/plasticity/r-value.md)
- [uniaxial tensile test](/testing_characterisation/uniaxial-tensile-test.md)

[^R0042]: A New Yield Criterion for Orthotropic Sheet Metals under Plane-Stress Conditions (2000), p. 4, 5, 6, 8
