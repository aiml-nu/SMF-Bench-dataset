---
type: Defect
title: overpunching
description: Excessive punch stroke that drives local curvature beyond the lower threshold, ending the forming episode and wasting steps.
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

Excessive punch stroke that drives local curvature beyond the lower threshold, ending the forming episode and wasting steps.

# Key facts

- In the RL environment overpunch is flagged when K falls below -0.01 per mm, and the episode ends with a large penalty.[^R0266]
- Close punch effect 2 makes workpieces easier to overpunch near previously formed locations.[^R0266]

# Related concepts

- [close punch effect](/process_design_simulation/close-punch-effect.md)
- [deep reinforcement learning](/process_design_simulation/deep-reinforcement-learning.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 7, 9, 15
