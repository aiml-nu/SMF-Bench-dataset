---
type: Equation
title: tool configuration equation for local support
description: Matrix relation locating the supporting tool centre point from the forming tool centre point and the surface normal, used for local support strategy.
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

Matrix relation locating the supporting tool centre point from the forming tool centre point and the surface normal, used for local support strategy.

# Key facts

- For local support the y coordinates are not manipulated and the normal vector is computed from a generic tool path containing the tool centre point and contact point.[^R0269]

# Equations

- $S_{TCP} + n\,t + 2R + F_{TCP} = S_T$ — Relates the supporting tool centre point and forming tool centre point through the normal vector n, sheet thickness t and tool radius terms; as reproduced from the source, symbols are only partially defined in the text.[^R0269]

# Related concepts

- [tool-path calculation](/process_design_simulation/tool-path-calculation.md)
- [forming strategy local support](/process_design_simulation/forming-strategy-local-support.md)

[^R0269]: Novel Incremental Sheet Forming System with Tool-Path Calculation Approach (2014), p. 5
