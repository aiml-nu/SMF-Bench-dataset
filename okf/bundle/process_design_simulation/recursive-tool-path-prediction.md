---
type: Model
title: recursive tool path prediction
description: A framework that repeatedly predicts punch location and stroke from the current and target workpiece shapes, running an FE step each iteration until the current shape matches the target.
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

A framework that repeatedly predicts punch location and stroke from the current and target workpiece shapes, running an FE step each iteration until the current shape matches the target.

# Key facts

- The framework predicts punch location and punch stroke for each deformation step and recursively chains steps from the blank sheet to the target shape.[^R0274]
- At application time the predicted punch parameters are used in an FE simulation, the resulting geometry is pre-processed to a binary image and fed back as the current workpiece input until it conforms to the target within a prescribed extent.[^R0274]
- Training data were restricted to one tool path per target shape, since one-to-many label pairs make a regression model average between labels.[^R0274]

# Related concepts

- [punch location](/process_design_simulation/punch-location.md)
- [punch stroke](/process_design_simulation/punch-stroke.md)
- [deep learning](/process_design_simulation/deep-learning.md)
- [consecutive free-form stamping](/tooling_equipment/consecutive-free-form-stamping.md)

[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 2, 13, 15
