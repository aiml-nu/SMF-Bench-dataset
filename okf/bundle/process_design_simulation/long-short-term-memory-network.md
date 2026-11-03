---
type: Model
title: long short-term memory network
description: A recurrent neural network architecture used to learn temporal and spatial features for predicting tool paths in sheet metal stamping.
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

A recurrent neural network architecture used to learn temporal and spatial features for predicting tool paths in sheet metal stamping.

# Key facts

- Models that learn both spatial and temporal features from inputs outperform models that learn only spatial features in tool path prediction.[^R0274]
- As learning complexity increases, the performance of both single feature extractor and cascaded LSTM networks deteriorates by over 10 %.[^R0274]
- High misprediction ratio of the LSTM models was found at location 101 and stroke 1 mm; this could be reduced by dataset structure design and adding local feature extractors.[^R0274]

# Related concepts

- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [deep learning](/process_design_simulation/deep-learning.md)

[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 39
