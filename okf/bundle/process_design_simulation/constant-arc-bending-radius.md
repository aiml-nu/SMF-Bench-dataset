---
type: Equation
title: constant arc bending radius
description: Calculation of the bend radius for a curved element formed at a given angle from its developed arc length, the bend angle and the k-factor.
tags: []
sources:
- id: R0490
  resource: /references/R0490.md
  title: Roll Forming Handbook
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Calculation of the bend radius for a curved element formed at a given angle from its developed arc length, the bend angle and the k-factor.

# Key facts

- The bend radius for a curved element is computed from its arc length and bend angle using the k-factor of the material.[^R0490]
- In the worked example with k = 0.33 and thickness 0.20, bend radii of 0.732 and 0.333 were obtained at 30 and 60 degrees respectively.[^R0490]

# Equations

- $R = \frac{180}{\pi}\frac{L}{\alpha} - k\,t$ — R is the inside bend radius, L is the arc length of the curved element (developed length), alpha is the bend angle in degrees, k is the neutral axis factor and t is the material thickness.[^R0490]

# Related concepts

- [k-factor](/springback_residual/k-factor.md)
- [blank size calculation](/process_design_simulation/blank-size-calculation.md)

[^R0490]: Roll Forming Handbook (2005), p. 145
