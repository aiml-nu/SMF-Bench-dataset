---
type: Property
title: forming goal achievement
description: Metric of how well the final K-graph meets the forming thresholds, relative to the initial K-graph.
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

Metric of how well the final K-graph meets the forming thresholds, relative to the initial K-graph.

# Key facts

- Goal achievement is defined as one minus the final out-of-threshold K area divided by the initial out-of-threshold K area, expressed as a percentage.[^R0266]
- Good goal achievement does not guarantee good dimensional accuracy, because excess K area on one side of the X-axis can distort the shape.[^R0266]

# Equations

- $G = 1 - \frac{K^{out THLD}_{final}}{K^{out THLD}_{initial}}$ — G is goal achievement; K^{out THLD} is the K-graph area outside the forming threshold, measured at the final and initial states.[^R0266]

# Related concepts

- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [overpunch](/quality_defects/overpunch.md)
- [dimension error](/quality_defects/dimension-error.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 20, 22
