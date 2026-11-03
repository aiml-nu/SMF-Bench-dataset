---
type: Model
title: supervised learning
description: Training LSTM models with CNN feature extractors (VGG16, ResNet34, ResNet50) on tool paths from reinforcement learning to generalise the forming pattern to new workpiece segments.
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

Training LSTM models with CNN feature extractors (VGG16, ResNet34, ResNet50) on tool paths from reinforcement learning to generalise the forming pattern to new workpiece segments.

# Key facts

- Three LSTM models with VGG16, ResNet34 and ResNet50 feature extractors were trained on 1315 data points from 25 tool paths, split 90% training and 10% testing.[^R0266]
- The VGG16 LSTM trained on 25 tool paths achieved the best goal achievement (99.54% average over 10 variants) and a maximum dimension error of about 0.45 mm.[^R0266]
- Training with 20 instead of 25 tool paths raised generalisation loss from about 0.25 mm to about 0.33 mm, showing more data improves generalisation.[^R0266]

# Related concepts

- [reinforcement learning](/process_design_simulation/reinforcement-learning.md)
- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [dimension error](/quality_defects/dimension-error.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 18, 22, 24
