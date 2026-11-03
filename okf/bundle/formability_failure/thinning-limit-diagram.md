---
type: Model
title: thinning limit diagram
description: Representation of the forming limit curve in thickness strain versus minor strain via the volume constancy law, giving maximum thickness strain before necking for linear and nonlinear strain paths.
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

Representation of the forming limit curve in thickness strain versus minor strain via the volume constancy law, giving maximum thickness strain before necking for linear and nonlinear strain paths.

# Key facts

- The thinning limit curve is an isometric representation of the forming limit curve obtained with the volume constancy law and gives the maximum thickness strain reachable at a given minor strain before necking.[^R0055]
- Thinning limits for bilinear strain paths of HC300X dual phase steel (1 mm) were fitted with a second-order polynomial regression in five factors, providing direct prediction of failure by tearing from excessive thinning.[^R0055]
- A hypothesis proposed for evaluation of bilinear strain paths requires that thickness strain and minor strain be checked individually at pre- and post-forming, with thickness strain exceeding minor strain, since identical effective strain gives identical formability on the same isotropic hardening curve.[^R0055]

# Equations

- $f(\beta,\lambda)=\text{second-order polynomial in }\varepsilon_{31},\beta,\bar{\gamma},l(\beta),l(\bar{\gamma})$ — Metamodel of maximum thickness strain for a given prestrain; coefficients fitted by least squares (Table 1 of the paper)[^R0055]

# Related concepts

- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [forming limit curve](/formability_failure/forming-limit-curve.md)
- [strain path](/formability_failure/strain-path.md)
- [necking](/formability_failure/necking.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 123, 124, 125, 126
