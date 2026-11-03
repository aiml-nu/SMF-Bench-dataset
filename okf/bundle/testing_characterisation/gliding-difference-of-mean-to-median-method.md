---
type: Operation
title: gliding difference of mean to median method
description: Time dependent method that locates the onset of necking at the maximum of the difference between gliding mean and gliding median of the thinning rate.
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

Time dependent method that locates the onset of necking at the maximum of the difference between gliding mean and gliding median of the thinning rate.

# Key facts

- A gliding window of 7 to 15 points, depending on frame rate, is used; the median reduces noise while the mean reflects average change.[^R0503]
- The difference between mean and median peaks when the thinning rate accelerates, and this maximum defines the onset of unstable necking.[^R0503]
- This method had the smallest accuracy among those compared, with strain values tending to be too high, though less so than the correlation coefficient method.[^R0503]

# Related concepts

- [thinning rate](/formability_failure/thinning-rate.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [unstable necking](/formability_failure/unstable-necking.md)

[^R0503]: Time Dependent FLC Determination — Comparison of Different Algorithms to Detect the Onset of Unstable Necking before Fracture (2013), p. 4, 7
