---
type: Equipment
title: G-code
description: Numerical control program generated from tool path X, Y, Z coordinates to drive CNC machines; typically has start (header), intermediate (tool movement) and end (footer) sections.
tags: []
sources:
- id: R0272
  resource: /references/R0272.md
  title: Tool path planning for hole-flanging process using single point incremental forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Numerical control program generated from tool path X, Y, Z coordinates to drive CNC machines; typically has start (header), intermediate (tool movement) and end (footer) sections.

# Key facts

- X, Y and Z tool path coordinates can be converted into G-code that is fed directly to CNC machines.[^R0272]
- The header uses G90 for absolute positioning, G21 for millimetre units and M28 for absolute distance; the footer uses M5 to stop spindle rotation and G28 to return the tool to home position.[^R0272]
- G-code generated this way can be checked by simulation in open-source NC viewer software before machining.[^R0272]

# Related concepts

- [tool path](/process_design_simulation/tool-path.md)
- [MATLAB](/process_design_simulation/matlab.md)

[^R0272]: Tool path planning for hole-flanging process using single point incremental forming (2024), p. 2, 3, 6
