---
type: Model
title: ductile failure criterion
description: Phenomenological models predicting failure strain as a function of stress triaxiality, calibrated from Nakajima test data.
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

Phenomenological models predicting failure strain as a function of stress triaxiality, calibrated from Nakajima test data.

# Key facts

- Four phenomenological ductile failure criteria (Johnson-Cook, Bai-Wierzbicki with four and six parameters, and the modified Mohr-Coulomb criterion) were calibrated for DP600 by least squares fitting in Matlab.[^R0055]
- The Bai-Wierzbicki six-parameter criterion gave the best overall fit, while the Johnson-Cook criterion, which predicts a constant failure strain, gave the worst fit with the largest RMSE.[^R0055]
- The Bai-Wierzbicki four-parameter and modified Mohr-Coulomb criteria both overestimate failure strain at low triaxiality and underestimate it at high triaxiality, and both force equal maxima at uniaxial and equibiaxial tension, which fails to capture the better biaxial formability of the steel.[^R0055]
- Goodness of fit was judged visually, by residual plots, and by sum of squared errors (SSE) and root mean squared error (RMSE), as recommended by Zadpoor et al.[^R0055]

# Related concepts

- [stress triaxiality](/formability_failure/stress-triaxiality.md)
- [failure strain](/formability_failure/failure-strain.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [root mean squared error](/testing_characterisation/root-mean-squared-error.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 133, 134
