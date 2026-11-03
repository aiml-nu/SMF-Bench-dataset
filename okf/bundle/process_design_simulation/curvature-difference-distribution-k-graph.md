---
type: Model
title: curvature difference distribution (K-graph)
description: Representation of workpiece shape as a curvature difference along node locations, computed as the target curvature minus the current curvature, used as the RL state.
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

Representation of workpiece shape as a curvature difference along node locations, computed as the target curvature minus the current curvature, used as the RL state.

# Key facts

- Local curvature is computed as the Menger curvature, the reciprocal of the radius of the circle through a point and its two adjacent points.[^R0266]
- The forming goal is reached when max(|K|) is at most 0.01 per mm, meaning the workpiece is close to its target shape.[^R0266]
- The shape can be regenerated from the K-graph because nodes are spaced 0.1 mm apart.[^R0266]

# Equations

- $K = K_T - K_C$ — curvature difference distribution: target curvature K_T minus current curvature K_C at each node[^R0266]

# Related concepts

- [tool path planning](/process_design_simulation/tool-path-planning.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 4, 6, 7
