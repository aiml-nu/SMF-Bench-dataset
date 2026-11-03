---
type: Phenomenon
title: element erosion
description: Deletion of finite elements once a failure criterion is met, here based on stress-state-dependent plastic strain to failure.
tags: []
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Deletion of finite elements once a failure criterion is met, here based on stress-state-dependent plastic strain to failure.

# Key facts

- MAT224_GYS and MAT224 use identical element erosion criteria, so failure history variables (plastic strain to failure, damage, triaxiality, effective stress) matched between the two models in uni-axial tension, plane strain tension and non-proportional loading tests.[^R0043]
- Element is deleted when NUMINT integration points have failed.[^R0043]

# Related concepts

- [generalized yield surface](/plasticity/generalized-yield-surface.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 101, 117, 118, 119
