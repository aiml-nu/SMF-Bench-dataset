---
type: Model
title: crystal plasticity fast Fourier transform
description: Meshless full-field crystal plasticity solver on a regular voxel grid that uses FFT to solve the periodic unit cell problem, avoiding large matrix inversions.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Meshless full-field crystal plasticity solver on a regular voxel grid that uses FFT to solve the periodic unit cell problem, avoiding large matrix inversions.

# Key facts

- CP-FFT eliminates the matrix inversion bottleneck of CP-FEM and needs only a regular voxel grid instead of an advanced mesh.[^R0407]
- CP-FFT requires periodic boundary conditions and uniform grids, which makes it less flexible than CP-FEM for complex geometries and near grain boundaries.[^R0407]

# Related concepts

- [crystal plasticity finite element method](/process_design_simulation/crystal-plasticity-finite-element-method.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 100, 101
