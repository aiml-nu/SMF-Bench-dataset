---
type: Model
title: crystal plasticity fast Fourier transform method
description: Full-field crystal plasticity solver using FFT on a voxel grid with periodic boundary conditions and volume-averaged deformation gradients, implemented in DAMASK.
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

Full-field crystal plasticity solver using FFT on a voxel grid with periodic boundary conditions and volume-averaged deformation gradients, implemented in DAMASK.

# Key facts

- Full-field crystal plasticity models that use 3D microstructure representations give the best bulk predictions of texture evolution and plastic anisotropy compared with simpler approaches.[^R0062]
- FFT solutions require periodic boundary conditions, so the polycrystal morphology is forced to be periodic in the sample directions.[^R0062]
- The loading direction can be changed for a fixed microstructure by rotating the macroscopic deformation gradient, keeping grain neighbourhoods constant.[^R0062]

# Equations

- $F_{app} = R_{BC} F_{BC} R_{BC}^{\top}$ — Applied deformation gradient obtained by rotating the macroscopic boundary condition F_BC by the in-plane inclination rotation R_BC.[^R0062]

# Related concepts

- [crystal plasticity](/plasticity/crystal-plasticity.md)
- [r-value](/plasticity/r-value.md)
- [numerical discretization](/process_design_simulation/numerical-discretization.md)
- [periodic boundary condition](/process_design_simulation/periodic-boundary-condition.md)

[^R0062]: A numerical study of the influence of crystal plasticity modeling parameters on the plastic anisotropy of rolled aluminum sheet (2020), p. 2, 7, 8, 9
