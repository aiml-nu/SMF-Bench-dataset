---
type: Model
title: deep supervised learning
description: Neural network models trained on RL-generated tool paths to predict punch strokes for segment groups, enabling generalisation to new workpieces.
tags: []
sources:
- id: R0266
  resource: /references/R0266.md
  title: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Neural network models trained on RL-generated tool paths to predict punch strokes for segment groups, enabling generalisation to new workpieces.

# Key facts

- A CNN LSTM model with ResNet34 or ResNet50 feature extractor was trained on tool paths learned by RL to predict the punch stroke for the next step, using MSE loss and the Adam optimiser.[^R0266]
- The workpiece is segmented into three groups of segment shapes (half-wave, quarter-wave, constant-value), and each group has its own supervised model, so new workpieces are assembled from segment predictions.[^R0266]

# Related concepts

- [deep reinforcement learning](/process_design_simulation/deep-reinforcement-learning.md)
- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [generalisation gap](/process_design_simulation/generalisation-gap.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 4, 5, 11
