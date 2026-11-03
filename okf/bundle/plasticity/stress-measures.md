---
type: Model
title: stress measures
description: Cauchy, first and second Piola-Kirchhoff stresses are related by deformation gradient and volume ratio; in linear analysis they coincide.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Cauchy, first and second Piola-Kirchhoff stresses are related by deformation gradient and volume ratio; in linear analysis they coincide.

# Key facts

- The second Piola-Kirchhoff stress S is symmetric and in small strain equals Cauchy stress in value, though its directions rotate with the body.[^R0077]
- The first Piola-Kirchhoff stress P is non-symmetric and relates present-configuration forces to undeformed areas; it is sometimes called nominal stress.[^R0077]
- In geometrically linear analysis the stress measures converge to the same values; in nonlinear analysis stress should be interpreted as second Piola-Kirchhoff stress.[^R0077]

# Equations

- $S = F^{-1} P$ — Second Piola-Kirchhoff stress from first Piola-Kirchhoff stress P and deformation gradient F[^R0077]
- $\sigma = J^{-1} P F^{T} = J^{-1} F S F^{T}$ — Cauchy stress from P, S, F; J is volume ratio det F[^R0077]

# Related concepts

- [deformation gradient](/plasticity/deformation-gradient.md)
- [cauchy stress](/plasticity/cauchy-stress.md)
- [second piola-kirchhoff stress](/plasticity/second-piola-kirchhoff-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 222, 230
