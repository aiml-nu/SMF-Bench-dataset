---
type: Phenomenon
title: curvature prediction error
description: Local curvature change caused by a punch that depends on the amount of prior deformation nearby; CPE1 increases required stroke and CPE2 is an unintended curvature effect at nearby nodes.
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

Local curvature change caused by a punch that depends on the amount of prior deformation nearby; CPE1 increases required stroke and CPE2 is an unintended curvature effect at nearby nodes.

# Key facts

- CPE1: more prior deformation near a node location requires a larger punch stroke to achieve the same local shape change.[^R0266]
- CPE1 escalates as the forming progresses, so larger stroke values are needed in later steps.[^R0266]
- CPE2 is a curvature effect where a punch changes curvature at nearby locations; it accumulates along the tool path and can produce overpunch at the first punch location.[^R0266]

# Related concepts

- [tool path planning](/process_design_simulation/tool-path-planning.md)
- [overpunch](/quality_defects/overpunch.md)
- [reinforcement learning](/process_design_simulation/reinforcement-learning.md)

[^R0266]: A generalisable tool path planning strategy for free-form sheet metal stamping through deep reinforcement and supervised learning (2024), p. 18, 20
