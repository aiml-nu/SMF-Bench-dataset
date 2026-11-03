---
type: Operation
title: mesh discretization
description: Choice of blank element density near tool radii, which controls the accuracy of FE springback prediction.
tags: []
sources:
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Choice of blank element density near tool radii, which controls the accuracy of FE springback prediction.

# Key facts

- Common recommendation is that an element in contact with the tool radius covers 5 to 10 degrees of turning angle, but 5 degrees per element is too CPU-expensive for industrial parts.[^R0085]
- About 10 elements over the tool radius (about 9 degrees per element) give roughly 1% accuracy in the bending-under-tension study.[^R0085]
- The 10-element rule was confirmed in a top-hat test where the shape after unloading stopped changing significantly from 9 degrees per element upward.[^R0085]

# Related concepts

- [springback](/springback_residual/springback.md)
- [finite element analysis](/process_design_simulation/finite-element-analysis.md)

[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 3
