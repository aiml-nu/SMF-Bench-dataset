---
type: Operation
title: displacement adjustment
description: Compensation method that shifts die surface nodes opposite to the springback displacement and iterates until the formed part meets accuracy requirements.
tags: []
sources:
- id: R0081
  resource: /references/R0081.md
  title: Die Surface Compensation Based on the Springback
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Compensation method that shifts die surface nodes opposite to the springback displacement and iterates until the formed part meets accuracy requirements.

# Key facts

- Displacement adjustment moves die surface nodes along the opposite direction of springback and converges quickly with few iterations.[^R0081]
- In the iterative procedure, normal deviations of nodes between the model before and after springback are checked against accuracy; if not met, die nodes are amended and the process repeats.[^R0081]

# Related concepts

- [die surface compensation](/springback_residual/die-surface-compensation.md)
- [springback](/springback_residual/springback.md)

[^R0081]: Die Surface Compensation Based on the Springback (2012), p. 2
