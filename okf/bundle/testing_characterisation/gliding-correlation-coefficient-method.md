---
type: Operation
title: gliding correlation coefficient method
description: Variant of the correlation coefficient method using a fixed-size moving window, with a linear time trend added to avoid r = 0 instability.
tags: []
sources:
- id: R0503
  resource: /references/R0503.md
  title: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Variant of the correlation coefficient method using a fixed-size moving window, with a linear time trend added to avoid r = 0 instability.

# Key facts

- A linear function in time with slope between 0.1 and 1 is added to the acceleration curve to avoid the mathematical instability at r = 0.[^R0503]
- With a fixed number of points moving along time, r stays above zero; it is near 1 at the start and dips when acceleration rises, then returns toward 1.[^R0503]
- It is reasonably stable from uniaxial to biaxial strain states but gave strain values that tend to be too low.[^R0503]

# Related concepts

- [correlation coefficient method](/testing_characterisation/correlation-coefficient-method.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)

[^R0503]: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture (2013), p. 4, 7
