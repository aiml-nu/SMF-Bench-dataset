---
type: Practice
title: plane strain fracture strain prediction
description: Practice of estimating AHSS plane strain fracture strain from VDA bend angle, uniform elongation and bend severity when DIC data are unavailable, for use in forming and crash CAE.
tags: []
sources:
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Practice of estimating AHSS plane strain fracture strain from VDA bend angle, uniform elongation and bend severity when DIC data are unavailable, for use in forming and crash CAE.

# Key facts

- The fitted prediction was evaluated on 26 independent AHSS test cases from literature (590 to 1500 MPa), giving R-sq of 0.86 against the ideal y = x line, with slight underprediction (slope 0.95).[^R0508]
- Analysts should use the mean prediction with its 95% confidence and prediction intervals because fracture strain is inherently variable; the prediction interval is for a new measurement.[^R0508]
- The predicted value is a major strain; the analyst must assume a constitutive model to convert it to an equivalent strain for simulation.[^R0508]

# Related concepts

- [bend angle prediction correlation](/springback_residual/bend-angle-prediction-correlation.md)
- [plane strain fracture strain](/formability_failure/plane-strain-fracture-strain.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0508]: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels (2023), p. 18, 19, 20
