---
type: Model
title: failure assessment diagram
description: Plot of fracture parameter Kr against normalised load Lr separating safe and unsafe states, used for structural integrity assessment with residual stress.
tags: []
sources:
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Plot of fracture parameter Kr against normalised load Lr separating safe and unsafe states, used for structural integrity assessment with residual stress.

# Key facts

- The failure assessment diagram plots normalised stress intensity Kr against normalised load Lr, normalised by material toughness and plastic limit load.[^R0311]
- Secondary stresses including residual stress affect only the vertical Kr position on the diagram.[^R0311]
- The R6 diagram is based on elastic-perfectly plastic behaviour and is conservative for materials that harden with straining.[^R0311]

# Equations

- $K_r = (1 - 0.14 L_r^2)[0.3 + 0.7 \exp(-0.65 L_r^6)] \text{ for } L_r \le L_r^{max}; K_r = 0 \text{ for } L_r > L_r^{max}$ — Option 1 failure assessment curve; K_r normalised stress intensity, L_r normalised load, L_r^max plastic collapse cut-off, often taken as (sigma_y + sigma_uts)/(2 sigma_y)[^R0311]

# Related concepts

- [residual stress](/springback_residual/residual-stress.md)

[^R0311]: Residual stress and its role in failure (2007), p. 44, 46
