---
type: Operation
title: sweepline event point
description: Sweepline orientations at which the start, finish or top vertex of the Minkowski sum changes, where the global optimum is searched.
tags: []
sources:
- id: R0530
  resource: /references/R0530.md
  title: Stamping strip layout for optimal raw material utilization
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Sweepline orientations at which the start, finish or top vertex of the Minkowski sum changes, where the global optimum is searched.

# Key facts

- Utilization for a straight edge of the Minkowski sum is monotonic in angle when no edge width is added, so optima occur at event points.[^R0530]
- With edge width, a local maximum can lie between event points and its angle is found from a closed-form expression.[^R0530]
- For a 22-vertex part, 34 event points were checked in about 0.10 s; a 442-vertex automotive blank with 460 event points took 11.9 s on a 550 MHz PC.[^R0530]

# Related concepts

- [minkowski sum](/process_design_simulation/minkowski-sum.md)
- [material utilisation](/economics_sustainability/material-utilization.md)
- [blank orientation](/process_design_simulation/blank-orientation.md)

[^R0530]: Stamping strip layout for optimal raw material utilization (2000), p. 6, 8
