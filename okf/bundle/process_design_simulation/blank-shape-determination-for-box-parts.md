---
type: Operation
title: blank shape determination for box parts
description: Computing the blank outline of a flanged or flangeless box part by summing areas of primitive shapes and applying a surface area equation.
tags: []
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Computing the blank outline of a flanged or flangeless box part by summing areas of primitive shapes and applying a surface area equation.

# Key facts

- Assuming constant sheet thickness, blank surface area equals the sum of the areas of primitive shapes such as corners, edges, bottom, and side walls.[^R0402]
- For a flangeless part, the blank area formula is obtained by setting flange radius and flange width to zero.[^R0402]
- Trimming allowance must be added to the flange or height of the box.[^R0402]

# Equations

- $L_B = b + 2\left(h_s + \frac{\pi}{4}(2r_b) + \frac{\pi}{4}(2r_t)\right)$ — blank length; b part inner length, h_s side wall height, r_b bottom radius, r_t flange die radius[^R0402]
- $W_B = a + 2\left(h_s + \frac{\pi}{4}(2r_b) + \frac{\pi}{4}(2r_t)\right)$ — blank width; a part inner width[^R0402]

# Related concepts

- [corner radius in box drawing](/process_design_simulation/corner-radius-in-box-drawing.md)
- [ear formation](/quality_defects/ear-formation.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 139, 140
