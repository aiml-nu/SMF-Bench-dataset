---
type: Operation
title: bi-cubic B-spline surface fitting
description: Reconstruction of a CAD surface from compensated discrete FE nodes using bi-cubic B-spline interpolation with chord-length parameterization and Bessel tangents.
tags: []
sources:
- id: R0081
  resource: /references/R0081.md
  title: Die Surface Compensation Based on the Springback
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Reconstruction of a CAD surface from compensated discrete FE nodes using bi-cubic B-spline interpolation with chord-length parameterization and Bessel tangents.

# Key facts

- FE node data cannot be applied directly to mold CAD, so it must be converted to CAD surfaces; bi-cubic B-spline surface interpolation is used for this.[^R0081]
- Data points are parameterized by build-up chord length, which yields smoother curves with tangent vector norms closer to unit length.[^R0081]
- Endpoint and corner tangents are determined with the Bessel method from three neighbouring points, and the NURBS surface is then built in the ACIS kit.[^R0081]

# Equations

- $u_i=u_{i-1}+\Delta p_{i-1}/\sum|\Delta p|$ — Chord-length parameter of data point i along the U direction; delta p is the chord vector between successive points.[^R0081]

# Related concepts

- [die surface compensation](/springback_residual/die-surface-compensation.md)

[^R0081]: Die Surface Compensation Based on the Springback (2012), p. 4
