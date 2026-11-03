---
type: Model
title: gaussian mixture model
description: Statistical model representing strain distribution as a weighted sum of Gaussian components, used to quantify bimodality and a necking intensity indicator in FLC tests.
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

Statistical model representing strain distribution as a weighted sum of Gaussian components, used to quantify bimodality and a necking intensity indicator in FLC tests.

# Key facts

- The Gaussian mixture model is a weighted sum of K Gaussian components with weights summing to 1, fitted here by the expectation maximization method with tolerance 1e-8 and at most 400 iterations.[^R0055]
- A two-component model separates facets inside the strain concentration (component 2) from those outside (component 1); the difference in component means rises from 0.0002 to 0.0155 as necking develops.[^R0055]

# Equations

- $f(x)=\sum_{i=1}^{K} w_i\, p_i(x), \quad \sum_{i=1}^{K} w_i = 1$ — Gaussian mixture density: f overall density, w_i weight of component i, p_i density of component i, K number of components[^R0055]

# Related concepts

- [necking](/formability_failure/necking.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [digital image correlation](/testing_characterisation/digital-image-correlation.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 72
