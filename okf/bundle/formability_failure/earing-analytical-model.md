---
type: Equation
title: earing analytical model
description: First-approximation analytical relation predicting cup height profile from r-value directionality and blank and cup geometry.
tags: []
sources:
- id: R0500
  resource: /references/R0500.md
  title: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

First-approximation analytical relation predicting cup height profile from r-value directionality and blank and cup geometry.

# Key facts

- The analytical model assumes no deformation at the flat punch head, so wall deformation is mapped to the flange deformation, and it uses mid-plane geometry neglecting sheet thickness.[^R0500]
- The analytical approach predicted six and eight ears in agreement with FE results for AA2090-T3 and the fictitious material FM8.[^R0500]

# Equations

- $H_h = r_p + (R_b - R_c) + \frac{r_{h+90}}{r_{h+90}+1}\left[(R_c - R_b) + R_b \ln\frac{R_b}{R_c}\right]$ — Total cup height at angle h from rolling direction; r_p punch profile radius, R_b blank radius, R_c cup wall mid-plane radius, r_{h+90} r-value at angle h+90 degrees[^R0500]
- $\varepsilon_\theta = \ln\frac{R_c}{R}$ — Circumferential strain of cup wall, with R the current radius and R_c the cup wall radius[^R0500]

# Related concepts

- [r-value](/plasticity/r-value.md)
- [earing](/quality_defects/earing.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)

[^R0500]: Prediction of six or eight ears in a drawn cup based on a new anisotropic yield function (2006), p. 11, 12, 17
