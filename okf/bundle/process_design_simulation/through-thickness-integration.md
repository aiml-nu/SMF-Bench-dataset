---
type: Operation
title: through-thickness integration
description: Numerical integration across the sheet thickness in shell elements; standard rules need many points when plastic discontinuities exist.
tags: []
sources:
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical integration across the sheet thickness in shell elements; standard rules need many points when plastic discontinuities exist.

# Key facts

- Standard rules such as trapezoidal integration need about 10 to 50 integration points through the thickness to minimise springback error, depending on material and process.[^R0085]
- Using more than 20 through-thickness integration points is computationally very demanding.[^R0085]
- With the trapezoidal rule, the integration error oscillates with in-plane tension, so practical point-count guidelines are difficult to define.[^R0085]
- An adaptive spline integration with 11 points achieved low error by locating and splitting at discontinuities, removing the oscillation.[^R0085]

# Related concepts

- [springback](/springback_residual/springback.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)
- [adaptive integration](/process_design_simulation/adaptive-integration.md)

[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 4, 5, 6
