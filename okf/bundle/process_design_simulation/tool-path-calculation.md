---
type: Operation
title: tool-path calculation
description: Generation of the tool trajectory for incremental forming, including calculating supporting-tool points and joint angles for two-sided systems.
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

Generation of the tool trajectory for incremental forming, including calculating supporting-tool points and joint angles for two-sided systems.

# Key facts

- For two-sided systems the generic tool path is first computed as in single point forming, then supporting points are calculated from it using the tool configuration equation.[^R0269]
- The inverse kinematics can be solved numerically or by recording joint positions while running the generic tool path without forming the sheet.[^R0269]

# Related concepts

- [two-sided incremental sheet forming](/process_design_simulation/two-sided-incremental-sheet-forming.md)

[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 13, 14
