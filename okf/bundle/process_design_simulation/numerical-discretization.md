---
type: Process
title: numerical discretization
description: Number of material points (voxels) per domain used in an FFT simulation; r-value converges as refinement increases.
tags: []
sources:
- id: R0062
  resource: /references/R0062.md
  title: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Number of material points (voxels) per domain used in an FFT simulation; r-value converges as refinement increases.

# Key facts

- Going from 103 to 323 material points changed the predicted r-value noticeably, but 323 to 643 gave little change, indicating steady state at the base 323 discretization.[^R0062]
- The base 323 discretization is sufficient and reduces computation time compared with 643.[^R0062]

# Related concepts

- [crystal plasticity fast Fourier transform method](/process_design_simulation/crystal-plasticity-fast-fourier-transform-method.md)
- [r-value](/plasticity/r-value.md)

[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 15, 16
