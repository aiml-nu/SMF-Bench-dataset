---
type: Test Method
title: curvature analysis
description: Curvature analysis quantifies surface deflection by comparing panel curvature, computed from section point sequences, with tool curvature, and is shown in colour-coded categories by surface analysis software.
tags:
- curvature analysis
- surface deflection
- springback
- surface analysis
- sheet metal forming
- inspection
sources:
- id: R0512
  resource: /references/R0512.md
  title: A robust prediction method of surface deflection using stoning simulation and curvature analysis
- id: R0519
  resource: /references/R0519.md
  title: Area of interest algorithm for surface deflection areas
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Curvature analysis quantifies surface deflection by computing the curvature of a formed panel from sequences of section points and comparing it with the tool curvature. Surface analysis software displays the resulting curvature differences in colour-coded categories so that inhomogeneous curvature changes become visible. The method is sensitive to the calculation method and to noise in the data.

# Key facts

### Measurement and correlation
- The maximum variation of curvature difference between the formed blank and the tool after springback is a measure of surface deflection that correlates with visual inspection and is effective for high-curvature surfaces. [^R0512]
- Colour-coded curvature categories from surface analysis software make inhomogeneous curvature changes visible. [^R0512]

### Sensitivity and limits
- Curvature results depend strongly on the calculation method and on noise in the data points. [^R0512]
- Curvature analysis can show complex geometry changes after springback, but as a standalone tool it produces diffuse information that needs expert interpretation. [^R0519]
- Curvature analysis is slower than stoning simulation because the adaptive span method is iterative. [^R0512]

# Equations
No equations are given in the notes.

# Practical guidance
- Choose the fitting span carefully, because curvature results depend on it and on data noise. [^R0512]
- Use curvature analysis together with expert interpretation rather than as a standalone tool. [^R0519]

# Related concepts

- [curvature](/springback_residual/curvature.md)
- [circle fitting](/testing_characterisation/circle-fitting.md)
- [adaptive span method](/testing_characterisation/adaptive-span-method.md)
- [fixed span method](/testing_characterisation/fixed-span-method.md)
- [surface deflection](/springback_residual/surface-deflection.md)
- [shape index](/testing_characterisation/shape-index.md)
- [principal curvature](/testing_characterisation/principal-curvature.md)
- [springback](/springback_residual/springback.md)

[^R0512]: A robust prediction method of surface deflection using stoning simulation and curvature analysis (2015), p. 1, 2, 5
[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 4
