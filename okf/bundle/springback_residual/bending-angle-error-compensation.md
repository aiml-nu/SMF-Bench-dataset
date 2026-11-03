---
type: Operation
title: bending angle error compensation
description: Predicting springback with a machine learning model and correcting the commanded bending angle so the final formed angle matches the target.
tags: []
sources:
- id: R0271
  resource: /references/R0271.md
  title: Error compensation and path planning for sheet metal bending process based on improved modeling algorithms
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Predicting springback with a machine learning model and correcting the commanded bending angle so the final formed angle matches the target.

# Key facts

- A GA-BPNN (genetic algorithm-backpropagation neural network) prediction model was developed and optimized to reduce springback's impact on the forming angle.[^R0271]
- Maximum forming angle errors were reduced from 2.45 degrees to 0.4 degrees and 0.15 degrees with different models.[^R0271]
- A 9-input model that includes material classification was adopted to further improve prediction accuracy.[^R0271]

# Related concepts

- [springback](/springback_residual/springback.md)
- [genetic algorithm backpropagation neural network](/process_design_simulation/genetic-algorithm-backpropagation-neural-network.md)

[^R0271]: Error compensation and path planning for sheet metal bending process based on improved modeling algorithms (2024), p. 1
