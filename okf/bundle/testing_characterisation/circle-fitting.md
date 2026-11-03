---
type: Operation
title: circle fitting
description: Least-squares fitting of a circle to a sequence of points (Kasa method) to estimate the osculating circle and thus curvature.
tags: []
sources:
- id: R0512
  resource: /references/R0512.md
  title: A robust prediction method of surface deflection using stoning simulation and curvature analysis
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Least-squares fitting of a circle to a sequence of points (Kasa method) to estimate the osculating circle and thus curvature.

# Key facts

- Kasa's circle fit uses a modified least-squares criterion that yields an analytical solution, instead of the geometric distance criterion.[^R0512]
- The osculating circle most closely approximates the curve near a point, and curvature is the reciprocal of its radius.[^R0512]

# Equations

- $\min \sum_{i=1}^{N}(d_i^2-R^2)$ — Kasa modified least-squares criterion for circle fit, where d_i is distance of point i from circle center and R the fitted radius[^R0512]
- $r=1/k$ — Radius of curvature r equals reciprocal of curvature k[^R0512]

# Related concepts

- [curvature analysis](/testing_characterisation/curvature-analysis.md)
- [curvature](/springback_residual/curvature.md)
- [adaptive span method](/testing_characterisation/adaptive-span-method.md)

[^R0512]: A robust prediction method of surface deflection using stoning simulation and curvature analysis (2015), p. 2, 3
