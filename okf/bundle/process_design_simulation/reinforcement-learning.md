---
type: Model
title: reinforcement learning
description: Learning a stroke-selection policy by trial with rewards; Q-learning variants such as Double-DQN outperformed policy gradient methods for tool path planning.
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

Learning a stroke-selection policy by trial with rewards; Q-learning variants such as Double-DQN outperformed policy gradient methods for tool path planning.

# Key facts

- Q-learning algorithms (Double-DQN, DQN, Dueling-DQN) outperformed policy gradient algorithms in free-form stamping tool path planning, with Double-DQN performing best.[^R0266]
- Double-DQN tool paths gave a maximum dimension error below 0.26 mm (0.87%) on the training target shape.[^R0266]
- The Double-DQN selects the punch location with the highest K value (heuristic 1) and learns stroke sizes that alternate between small and large values.[^R0266]

# Related concepts

- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [supervised learning](/process_design_simulation/supervised-learning.md)
- [curvature prediction error](/plasticity/curvature-prediction-error.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 17, 18, 23
