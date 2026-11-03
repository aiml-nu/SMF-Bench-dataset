---
type: Property
title: fold-line limit angle
description: Threshold angle between boundary normals above which an edge is treated as a fold line in the shell.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Threshold angle between boundary normals above which an edge is treated as a fold line in the shell.

# Key facts

- The default fold-line limit angle is 0.05 radians (about 3 degrees) and must be larger than 0 and less than pi/2.[^R0077]
- Angles larger than a few degrees are usually not meaningful for the limit.[^R0077]

# Related concepts

- [mitc shell formulation](/process_design_simulation/mitc-shell-formulation.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 615, 616
