---
type: Model
title: long short-term memory
description: A recurrent network designed to avoid the vanishing gradient problem, used here to encode the deformation history over four time steps and predict the next punch parameters.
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

A recurrent network designed to avoid the vanishing gradient problem, used here to encode the deformation history over four time steps and predict the next punch parameters.

# Key facts

- LSTM was developed to overcome the vanishing gradient problem that impairs learning from earlier time history in vanilla recurrent networks.[^R0274]
- The LSTM layer has 256 units and takes four time steps; shorter histories are zero-padded, and the LSTM output is added to the encoded target shape before a feed forward network.[^R0274]
- With three-punch data, the single LSTM beat the stacked LSTM by about 1 to 2 percent, and adding a stacked layer reduced accuracy.[^R0274]

# Related concepts

- [deep learning](/process_design_simulation/deep-learning.md)
- [recursive tool path prediction](/process_design_simulation/recursive-tool-path-prediction.md)

[^R0274]: Tool path planning of consecutive free-form sheet metal stamping with deep learning (), p. 23, 24, 35, 38
