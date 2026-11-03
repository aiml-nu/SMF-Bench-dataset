---
type: Phenomenon
title: bending strain distribution
description: In sheet bending the axial strain is the mid-surface strain plus a linear bending term y/rho that varies through the thickness.
tags: []
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

In sheet bending the axial strain is the mid-surface strain plus a linear bending term y/rho that varies through the thickness.

# Key facts

- Axial strain in a fibre at distance y from mid-thickness equals the mid-surface strain plus a bending strain, ln(1+y/rho), which is approximately y/rho because y is much smaller than the bend radius.[^R0412]
- Typical example: for a 2 mm sheet bent over a 50 mm radius, the outer fibre offset is about 0.3 mm, so the bending strain is well approximated by y/rho.[^R0412]
- When bending without tension the neutral axis stays at mid-thickness, so the mid-surface strain is zero and strain is purely y/rho.[^R0412]

# Equations

- $\epsilon_1=\epsilon_a+\epsilon_b=\ln\frac{l_s}{l_0}+\ln\left(1+\frac{y}{\rho}\right)$ — axial strain at distance y from mid-thickness; epsilon_a mid-surface strain, epsilon_b bending strain, l_s stretched mid-surface length, rho bend radius[^R0412]
- $l_s=\rho\theta$ — mid-surface length after bending through angle theta with radius rho[^R0412]

# Related concepts

- [plane strain bending](/plasticity/plane-strain-bending.md)
- [neutral axis](/plasticity/neutral-axis.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 193, 194, 198
