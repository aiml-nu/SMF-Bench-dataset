---
type: Model
title: cup height estimation
description: Approximate cup height at any stage of cylindrical deep drawing from volume constancy with constant thickness.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Approximate cup height at any stage of cylindrical deep drawing from volume constancy with constant thickness.

# Key facts

- Assuming constant thickness and neglecting corner effects, volume conservation gives cup height h from the blank radius R0 and cup radius ri.[^R0412]
- For R0/ri = 2.2 the cup height to radius ratio is about 1.9, so the cup height to diameter ratio is below 1, meaning deeper cups need redrawing.[^R0412]

# Equations

- $h = \frac{r_i}{2}\left[\left(\frac{R_0}{r_i}\right)^2 - 1\right]$ — cup height at any stage, with R0 initial blank radius and ri cup radius[^R0412]

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [redrawing](/process_design_simulation/redrawing.md)
- [drawing ratio](/process_design_simulation/drawing-ratio.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 238, 239
