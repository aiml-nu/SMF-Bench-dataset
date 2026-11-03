---
type: Model
title: linear regression
description: Statistical method used to predict forming limit curve strains from tensile properties and sheet thickness, with variable transformation to handle heteroscedasticity.
tags: []
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Statistical method used to predict forming limit curve strains from tensile properties and sheet thickness, with variable transformation to handle heteroscedasticity.

# Key facts

- A single global regression of major strain on minor strain, material parameters and thickness gave high R2 but non-random residuals, so separate regressions per sample geometry were used instead.[^R0055]
- Mild steels and high strength steels need separate slope treatment; their residual spread differs, so transformations such as logarithms of strain are applied to equalise spread.[^R0055]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [tensile test](/testing_characterisation/tensile-test.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 64, 65, 66
