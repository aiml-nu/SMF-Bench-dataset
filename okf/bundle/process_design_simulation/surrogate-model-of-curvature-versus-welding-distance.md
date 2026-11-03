---
type: Model
title: surrogate model of curvature versus welding distance
description: Regression surrogates relating average curvature to welding distance, valid only as interpolating trend descriptors within the measured range.
tags:
- surrogate model
- curvature
- welding distance
- regression
- laser forming
- trend model
sources:
- id: R0273
  resource: /references/R0273.md
  title: 'Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Regression surrogates (polynomial, exponential, logarithmic and power-law) are fitted to relate average curvature to welding distance. They describe trends in the measured data rather than the underlying physics. Their behaviour outside the measured range is not reliable.

# Key facts

### Fit behaviour
- A quadratic fit reproduces the local minimum near 6 mm and the increase at 12 mm within the measured range. It predicts negative curvature around 8 to 10 mm and unbounded growth on extrapolation [^R0273]
- Exponential and power-law surrogates are more physically plausible for large welding distances, though they underestimate the 12 mm point [^R0273]
- Linear and logarithmic fits drift to negative curvature at large distances, implying a non-observed reversal of bending direction [^R0273]

### Data limitations
- With only three initial data points the surrogate is underdetermined and prone to overfitting. The data set was extended to six distances [^R0273]

# Practical guidance
- Use the surrogates as qualitative trend descriptors, or as region-based tables for interpolation within the measured range [^R0273]
- Do not use the surrogates as design equations [^R0273]

# Related concepts

- [welding distance](/process_design_simulation/welding-distance.md)
- [curvature](/springback_residual/curvature.md)

[^R0273]: Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets (), p. 10, 11, 12
