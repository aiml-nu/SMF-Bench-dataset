---
type: Property
title: radius of curvature
description: Radius of the bent sheet, loaded (Ri) and after unloading (Rf); the change between them drives springback.
tags: []
sources:
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Radius of the bent sheet, loaded (Ri) and after unloading (Rf); the change between them drives springback.

# Key facts

- The change in curvature radius before and after unloading is proportional to bending moment divided by the product of modulus of elasticity and second moment of area.[^R0392]
- The initial radius of curvature can be estimated from roller spacing, sheet thickness and punch displacement using the arc-and-straight-segment geometry model.[^R0392]
- The estimated radius is sensitive to the geometric estimation method and to the punch displacement, and the model is strongly influenced by how the radius is estimated.[^R0392]

# Equations

- $\frac{1}{R_f} - \frac{1}{R_i} = \frac{M}{EI}$ — Change in curvature due to unloading; R_i loaded radius, R_f unloaded radius, M bending moment, E modulus of elasticity, I second moment of area.[^R0392]
- $R_i = \frac{s\tan\theta + t}{2} - p \cdot \frac{1}{\sin\theta}$ — Approximate initial radius from support span s, thickness t, punch displacement p and angle theta (as printed in source).[^R0392]

# Related concepts

- [springback](/springback_residual/springback.md)
- [elastic recovery](/springback_residual/elastic-recovery.md)
- [bending moment](/springback_residual/bending-moment.md)

[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 1, 2, 5, 7
