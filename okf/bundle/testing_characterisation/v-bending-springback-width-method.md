---
type: Operation
title: v-bending springback width method
description: Indirect estimate of V-bend springback from the measured final width of the part using geometric reconstruction, assuming symmetry and conserved arc length.
tags: []
sources:
- id: R0363
  resource: /references/R0363.md
  title: 'High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Indirect estimate of V-bend springback from the measured final width of the part using geometric reconstruction, assuming symmetry and conserved arc length.

# Key facts

- The springback angle can be estimated from only the final width after unloading, using symmetry, conservation of arc length and trigonometric projection.[^R0363]
- The width was measured with a calibrated digital calliper with ±0.01 mm accuracy, avoiding assumptions of fixed arc curvature.[^R0363]

# Equations

- $L_b = \frac{\pi}{4} R_p$ — Arc length of the 45° bent half-region, with punch radius R_p.[^R0363]
- $L_{st} = 100/2 - L_b$ — Length of the straight half-leg for a 100 mm specimen.[^R0363]
- $W/2 = \frac{\sin\beta\, L_b}{\pi/2-\beta} + \sin\beta\, L_{st}$ — Half projected width as function of beta after springback, solved numerically for beta given measured W.[^R0363]

# Related concepts

- [springback](/springback_residual/springback.md)
- [V-bending](/springback_residual/v-bending.md)

[^R0363]: High Voltage, High Hopes: A Cautionary Tale of Through-Thickness Electroplastic for Springback Reduction (2025), p. 10, 11, 12, 13
