---
type: Property
title: punch location
description: The position along the sheet at which the punch acts; in the study it is one of 1001 discrete positions on the upper surface and is predicted as a regression output.
tags: []
sources:
- id: R0274
  resource: /references/R0274.md
  title: Tool path planning of consecutive free-form sheet metal stamping with deep learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

The position along the sheet at which the punch acts; in the study it is one of 1001 discrete positions on the upper surface and is predicted as a regression output.

# Key facts

- 1001 evenly distributed discrete locations on the workpiece upper surface were selectable as punch positions, matching the number of surface mesh nodes.[^R0274]
- Location accuracy is computed as one minus the absolute relative error between predicted and true location, times 100.[^R0274]

# Equations

- $\text{accuracy}=\left(1-\left|\frac{\hat{y}-y}{y}\right|\right)\times 100$ — Prediction accuracy in percent, where y-hat is predicted and y is the ground truth punch location or stroke; set to zero if the error exceeds 100 percent.[^R0274]

# Related concepts

- [punch stroke](/process_design_simulation/punch-stroke.md)
- [recursive tool path prediction](/process_design_simulation/recursive-tool-path-prediction.md)

[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 8, 17
