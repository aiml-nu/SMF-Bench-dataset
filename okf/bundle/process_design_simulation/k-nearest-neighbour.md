---
type: Model
title: k-nearest neighbour
description: Classifier assigning a label from the k closest training points under a distance metric; Manhattan distance was used here.
tags: []
sources:
- id: R0519
  resource: /references/R0519.md
  title: Area of interest algorithm for surface deflection areas
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Classifier assigning a label from the k closest training points under a distance metric; Manhattan distance was used here.

# Key facts

- The k-NN classifier used Manhattan distance with power parameter p = 1 because the features have different scales and non-linear relations.[^R0519]
- Increasing k in k-NN raises recall but lowers accuracy, reflecting the bias-variance trade-off.[^R0519]

# Related concepts

- [area of interest](/quality_defects/area-of-interest.md)
- [random forest](/process_design_simulation/random-forest.md)

[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 7, 10
