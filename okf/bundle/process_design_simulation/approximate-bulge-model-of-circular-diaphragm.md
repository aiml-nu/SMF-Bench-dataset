---
type: Model
title: approximate bulge model of circular diaphragm
description: Simplified analysis of a clamped circular diaphragm assuming a spherical surface, uniform membrane strain and uniform thickness, relating pressure to bulge height.
tags: []
sources:
- id: R0566
  resource: /references/R0566.md
  title: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Simplified analysis of a clamped circular diaphragm assuming a spherical surface, uniform membrane strain and uniform thickness, relating pressure to bulge height.

# Key facts

- The approximate model assumes the surface is spherical, membrane strains are equal everywhere and thickness is uniform, and equates volume before and after deformation.[^R0566]
- In bulging a diaphragm the pressure may reach a maximum and then fall while bulging continues; rupture occurs when the pole strain reaches the forming limit, usually beyond the maximum pressure point.[^R0566]
- Metal forming processes are usually displacement controlled, so local necking governs the end point rather than the pressure maximum.[^R0566]

# Equations

- $t = t_0 \frac{a^2}{2\rho h}$ — Uniform sheet thickness after bulging; t0 initial thickness, a clamped radius, rho radius of curvature, h bulge height[^R0566]
- $p = 4\sigma t_0 \frac{1}{a^2}\left(1+(h/a)^2\right)^{-1}\cdot\frac{h}{1}\cdot\frac{1}{2}$ — Approximate bulge pressure for a spherical cap; sigma flow stress, t0 initial thickness, a clamped radius, h bulge height[^R0566]
- $\rho = \frac{a^2+h^2}{2h}$ — Radius of curvature of spherical cap; a clamped radius, h bulge height[^R0566]

# Related concepts

- [hydrostatic bulging test](/testing_characterisation/hydrostatic-bulging-test.md)
- [necking](/formability_failure/necking.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)

[^R0566]: 9 Stretching circular shells - in Mechanics of Sheet Metal Forming, 2nd ed. (Z. Marciniak, J.L. Duncan, S.J. Hu) (2002), p. 2, 3
