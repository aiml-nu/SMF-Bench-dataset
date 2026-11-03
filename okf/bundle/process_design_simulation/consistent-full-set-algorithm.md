---
type: Model
title: consistent full set algorithm
description: Contact-handling strategy in static implicit sheet forming FEM that solves nodal equilibrium and contact conditions together, with the contact error measured along the mesh normal (N-CFS) or the z direction (Z-CFS).
tags: []
sources:
- id: R0578
  resource: /references/R0578.md
  title: 'Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Contact-handling strategy in static implicit sheet forming FEM that solves nodal equilibrium and contact conditions together, with the contact error measured along the mesh normal (N-CFS) or the z direction (Z-CFS).

# Key facts

- The N-CFS method updates nodal positions along the mesh-normal direction rather than the z direction, which minimizes the extra nonequilibrium force and reduces conflict between contact and equilibrium.[^R0578]
- Z-CFS convergence becomes severe when the wall angle exceeds about 70 degrees in drawing simulations, and beyond 70 degrees convergence is almost unobtainable.[^R0578]
- In the SHEET-S comparison, N-CFS converged to a 36 mm punch height with an average of nine iterations per step at 1 mm per step, while Z-CFS diverged at about 19 mm punch travel.[^R0578]
- The direct nodal projection method works only for the stretching-dominated first part of stamping and fails when draw-in starts.[^R0578]

# Equations

- $D_N = \frac{D_z}{\sqrt{1+S_x^2}}$ — Contact distance along the mesh normal, where D_z is the z-distance from node to local tangent plane of the tool and S_x is the surface slope derivative of the mesh.[^R0578]

# Related concepts

- [line search](/process_design_simulation/line-search.md)
- [draw-in restraining force](/process_design_simulation/draw-in-restraining-force.md)
- [springback](/springback_residual/springback.md)

[^R0578]: Chapter 11: sheetforming analysis - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 27, 28, 29, 30
