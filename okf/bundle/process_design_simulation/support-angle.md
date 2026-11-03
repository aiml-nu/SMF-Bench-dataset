---
type: Property
title: support angle
description: Angle-based parameter describing the orientation of the supporting tool relative to the forming tool, expressed in percent.
tags: []
sources:
- id: R0265
  resource: /references/R0265.md
  title: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Angle-based parameter describing the orientation of the supporting tool relative to the forming tool, expressed in percent.

# Key facts

- The support angle is defined as the angle between the forming tool's longitudinal axis and the line through both tool center points; it is 0 % when the axes align and 100 % when the sheet surface normal passes through both tool centers.[^R0265]
- The support angle depends on the local wall angle at each toolpath point.[^R0265]

# Related concepts

- [wall angle](/formability_failure/wall-angle.md)
- [support force](/process_design_simulation/support-force.md)
- [duplex incremental forming](/process_design_simulation/duplex-incremental-forming.md)

[^R0265]: Automated parameterization of local support at every toolpath point in robot-based incremental sheet forming (2019), p. 2
