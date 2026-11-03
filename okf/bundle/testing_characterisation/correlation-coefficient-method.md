---
type: Operation
title: correlation coefficient method
description: Time dependent necking detection that tracks the correlation coefficient of the second time derivative of major strain or thinning, taking the maximum as the onset.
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

Time dependent necking detection that tracks the correlation coefficient of the second time derivative of major strain or thinning, taking the maximum as the onset.

# Key facts

- The correlation coefficient is computed from the first used time point to all subsequent points, starts at zero, peaks, and drops when unstable necking is reached.[^R0503]
- The method was found to give unstable evaluations and strain values often too high for the forming limit curve.[^R0503]

# Equations

- $r=\frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum (x_i-\bar{x})^2 \sum (y_i-\bar{y})^2}}$ — Pearson correlation coefficient between x (time) and y (second time derivative of strain or thinning); the summation runs over the points used.[^R0503]

# Related concepts

- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [gliding correlation coefficient method](/testing_characterisation/gliding-correlation-coefficient-method.md)
- [unstable necking](/formability_failure/unstable-necking.md)

[^R0503]: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture (2013), p. 2, 3, 7
