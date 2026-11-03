---
type: Property
title: normalized rms shape error
description: Metric comparing springback and target shapes, normalized by the analytical reference error.
tags: []
sources:
- id: R0087
  resource: /references/R0087.md
  title: A One-step Analytical Approach for Springback Compensation in Channel Forming Process
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Metric comparing springback and target shapes, normalized by the analytical reference error.

# Key facts

- The normalized RMS error is computed as the root of summed squared point shape errors over N test points, normalized by the analytical reference RMS R0 and scaled to percent.[^R0087]
- Experimental verification of the compensated channel gave a normalized RMS error of 3.7 percent against the target geometry.[^R0087]

# Equations

- $R_N = \frac{100}{R_0}\sqrt{\frac{1}{N}\sum_{j=1}^{N}\Delta y_j^2}$ — normalized RMS error R_N, shape error at point j is delta y_j, N number of points, R_0 reference RMS from analytical approach[^R0087]

# Related concepts

- [springback compensation](/springback_residual/springback-compensation.md)
- [finite element method](/process_design_simulation/finite-element-method.md)

[^R0087]: A One-step Analytical Approach for Springback Compensation in Channel Forming Process (2009), p. 5, 6
