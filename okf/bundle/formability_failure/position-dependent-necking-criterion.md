---
type: Model
title: position dependent necking criterion
description: Spatial method from ISO 12004-2 that fits an inverse parabola to strain distributions across the neck to find the limit strain.
tags: []
sources:
- id: R0507
  resource: /references/R0507.md
  title: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Spatial method from ISO 12004-2 that fits an inverse parabola to strain distributions across the neck to find the limit strain.

# Key facts

- The position dependent method is standardized in ISO 12004-2 and gave the most regular and repeatable limit strain data in the Marciniak test for AA5086.[^R0507]
- In the ISO method a second-order inverse polynomial f(x)=1/(ax^2+bx+c) is fitted over a window on each side of the crack, and the peak gives the limit strains.[^R0507]
- Because the fit assumes a centrally located crack, off-centre cracks produce asymmetric strain measurements and inaccurate parabola fits.[^R0507]
- The position dependent method gave conservative results in both Marciniak and Nakajima tests on AA5086.[^R0507]

# Equations

- $f(x) = \frac{1}{ax^2 + bx + c}$ — Inverse second-order polynomial fitted to the strain distribution across the necking zone; a, b, c are fit constants and x is position on the specimen.[^R0507]
- $W = 4\left[1 + \frac{\bar{\varepsilon}_{22}}{\bar{\varepsilon}_{11}}\right]$ — Fit window width on each side of the crack per ISO 12004-2; the bars denote averaged major and minor strains at the inner boundary points.[^R0507]

# Related concepts

- [necking criterion](/formability_failure/necking-criterion.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)

[^R0507]: Comparative Investigation of the Experimental Determination of AA5086 FLCs under Different Necking Criteria (2021), p. 2, 4, 8, 12
