---
type: Operation
title: trajectory planning for incremental forming
description: Determining tool velocities along paths; for ISF the maximum feed set by constraints is preferred, with surface quality and temperature as key constraints.
tags: []
sources:
- id: R0269
  resource: /references/R0269.md
  title: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Determining tool velocities along paths; for ISF the maximum feed set by constraints is preferred, with surface quality and temperature as key constraints.

# Key facts

- In incremental sheet forming tool life is less important than in machining, so optimal regimes at a given depth tend to use the maximum feed allowed by system constraints.[^R0269]
- Determining the constraints, including the dependence of surface quality on feed and temperature, is a complicated problem.[^R0269]
- High velocity processing with time-optimal cruising motion on given paths minimises travel time within robot limits.[^R0269]

# Related concepts

- [tool-path calculation](/process_design_simulation/tool-path-calculation.md)
- [surface quality](/quality_defects/surface-quality.md)

[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 12, 13
