---
type: Practice
title: area of interest
description: Region of a simulated part where surface deflection defects are likely and should be inspected or corrected.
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

Region of a simulated part where surface deflection defects are likely and should be inspected or corrected.

# Key facts

- A surface defect detection method without expert knowledge was proposed to filter areas of interest from FEM results, and a random forest classifier gave the best recall of 0.8630 and accuracy of 0.8679 on the test part.[^R0519]
- Area of interest detection with current manual methods (minor strain and curvature) reached an overall recall of 0.46 and precision of 0.78.[^R0519]

# Related concepts

- [sink mark](/quality_defects/sink-mark.md)
- [waviness](/quality_defects/waviness.md)
- [random forest](/process_design_simulation/random-forest.md)
- [k-nearest neighbour](/process_design_simulation/k-nearest-neighbour.md)
- [graph neural network](/process_design_simulation/graph-neural-network.md)

[^R0519]: Area of interest algorithm for surface deflection areas (2024), p. 9, 14
