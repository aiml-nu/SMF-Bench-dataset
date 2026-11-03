---
type: Model
title: random forest
description: Ensemble of decision trees each trained on random data and feature subsets, used here for area of interest classification.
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

Ensemble of decision trees each trained on random data and feature subsets, used here for area of interest classification.

# Key facts

- Random forest uses 100 decision trees, the upper limit given the five features; the entropy split criterion was chosen over the Gini criterion.[^R0519]
- Random forest on nodal data with oversampling gave the best recall and was preferred over segmented data, which gave better precision at lower depths.[^R0519]

# Related concepts

- [area of interest](/quality_defects/area-of-interest.md)
- [contour tree](/process_design_simulation/contour-tree.md)
- [k-nearest neighbour](/process_design_simulation/k-nearest-neighbour.md)

[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 7, 10
