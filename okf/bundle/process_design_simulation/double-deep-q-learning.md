---
type: Model
title: double deep q-learning
description: Q-learning variant that splits action selection and evaluation to reduce Q-value overestimation.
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

Q-learning variant that splits action selection and evaluation to reduce Q-value overestimation.

# Key facts

- Double-DQN decomposes the max operation of the target Q-value into action selection and action evaluation to alleviate overestimation by DQN.[^R0266]

# Related concepts

- [deep reinforcement learning](/process_design_simulation/deep-reinforcement-learning.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 8
