---
type: Property
title: stamping rate
description: Number of strokes per minute achievable in a die, conservatively limited by press capacity, material strain-rate threshold and die condition; it governs cycle time and machine cost.
tags: []
sources:
- id: R0544
  resource: /references/R0544.md
  title: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Number of strokes per minute achievable in a die, conservatively limited by press capacity, material strain-rate threshold and die condition; it governs cycle time and machine cost.

# Key facts

- The stamping rate is limited by the maximum press rate, the maximum rate giving a deformation speed below the material threshold, and the maximum rate for the chosen material and stamping method.[^R0544]
- Heavier dies, higher die wear and difficult lubrication each reduce the stamping rate.[^R0544]

# Equations

- $\text{Time} = \frac{1}{\text{StampingRate}}$ — Cycle time in minutes per stroke, where StampingRate is strokes per minute.[^R0544]

# Related concepts

- [progressive stamping](/process_design_simulation/progressive-stamping.md)
- [die life](/tooling_equipment/die-life.md)

[^R0544]: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models (2019), p. 10, 11
