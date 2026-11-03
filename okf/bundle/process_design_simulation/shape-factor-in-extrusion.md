---
type: Property
title: shape factor in extrusion
description: Correction factor for complex die openings, based on the ratio of actual to circular perimeter.
tags: []
sources:
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Correction factor for complex die openings, based on the ratio of actual to circular perimeter.

# Key facts

- Shape factor for a complex section depends on the ratio of the section perimeter to the perimeter of a circle with equal area.[^R0403]

# Equations

- $K_x=0.98+0.02\left(\frac{C_x}{C_c}\right)^{2.25}$ — Shape factor; C_x section perimeter, C_c perimeter of equal-area circle[^R0403]

# Related concepts

- [extrusion](/process_design_simulation/extrusion.md)
- [extrusion ratio](/plasticity/extrusion-ratio.md)

[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 292
