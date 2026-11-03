---
type: Operation
title: blank diameter determination for deep drawing
description: Calculating the starting blank diameter from the cup geometry using the constant-volume relationship, ignoring thinning.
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

Calculating the starting blank diameter from the cup geometry using the constant-volume relationship, ignoring thinning.

# Key facts

- Wall thickness of the cup equals half the difference between outside and inside cup diameters.[^R0403]
- The blank diameter relation holds when thinning of the cup wall is ignored; a cup of 74 mm outside diameter, 70 mm inside diameter and 48 mm height needs a blank of about 137 mm.[^R0403]

# Equations

- $D_b = \frac{\sqrt{D_o^2 + 4D_o h - ... }}{}$ — placeholder; see next equation[^R0403]
- $D_b = \sqrt{\frac{D_o^2 + (D_o^2 - D_i^2)(h - t)/t}{1}}$ — blank diameter from constant volume; D_o cup outside diameter, D_i cup inside diameter, h cup height, t wall thickness[^R0403]

# Related concepts

- [deep drawing](/process_design_simulation/deep-drawing.md)
- [constant volume relationship](/process_design_simulation/constant-volume-relationship.md)

[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 254, 258
