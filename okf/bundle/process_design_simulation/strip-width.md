---
type: Property
title: strip width
description: Width of the strip required for a blank at a given orientation, including bridge and edge widths.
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

Width of the strip required for a blank at a given orientation, including bridge and edge widths.

# Key facts

- Bridge width is accommodated by growing the blank by half the bridge width before optimisation; an optional edge width can be added on both sides of the skeleton.[^R0530]
- Strip width is not pre-specified in the optimisation but determined jointly with orientation, since stock width preferences are ignored.[^R0530]

# Equations

- $w_S = x_T \sin\theta + y_T \cos\theta + 2 w_E$ — Strip width w_S at sweepline angle theta, with (x_T,y_T) the top vertex of the Minkowski sum and w_E the edge width[^R0530]

# Related concepts

- [minkowski sum](/process_design_simulation/minkowski-sum.md)
- [bridge width](/process_design_simulation/bridge-width.md)
- [material utilisation](/economics_sustainability/material-utilization.md)

[^R0530]: Stamping strip layout for optimal raw material utilization (2000), p. 1, 2, 5
