---
type: Operation
title: secant iteration
description: Root search for the plastic multiplier in the GYS return algorithm; scale factor SFIEPM and iteration count NITER control it.
tags: []
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Root search for the plastic multiplier in the GYS return algorithm; scale factor SFIEPM and iteration count NITER control it.

# Key facts

- The root of the plastic multiplier equation must lie in the interval set by the first two initial guesses; SFIEPM scales that interval and can be tuned by trial and error if no solution is found.[^R0043]
- NITER sets the number of secant iterations, with default 100, performed within the solution interval.[^R0043]
- The yield function is monotonically decreasing in the plastic multiplier for strain-hardening materials, so exactly one positive root exists.[^R0043]

# Related concepts

- [return mapping](/process_design_simulation/return-mapping.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 100, 102, 140
