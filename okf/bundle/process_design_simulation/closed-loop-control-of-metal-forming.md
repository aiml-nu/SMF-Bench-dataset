---
type: Model
title: closed-loop control of metal forming
description: Control architecture in which measured workpiece properties are fed back to update the tool path online, compared with open-loop control that relies on off-line process planning.
tags: []
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Control architecture in which measured workpiece properties are fed back to update the tool path online, compared with open-loop control that relies on off-line process planning.

# Key facts

- Open-loop control of metal forming plans the tool path off-line from target properties and relies on actuator measurement only, which requires greater planning accuracy.[^R0151]
- Closed-loop control adds workpiece measurement of properties and an online process controller that updates the tool path, but the online loop may be too slow for production.[^R0151]

# Related concepts

- [shape control](/process_design_simulation/shape-control.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 78
