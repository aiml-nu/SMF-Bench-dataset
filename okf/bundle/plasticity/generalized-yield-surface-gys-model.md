---
type: Model
title: generalized yield surface gys model
description: Pressure-insensitive isotropic yield model using J2 and J3 with three coefficients that can represent tension-compression asymmetry and yield surfaces between Tresca and von Mises.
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

Pressure-insensitive isotropic yield model using J2 and J3 with three coefficients that can represent tension-compression asymmetry and yield surfaces between Tresca and von Mises.

# Key facts

- The GYS yield function is f = sigma_vm[c1 + c2 cos3theta + c3 cos^2 3theta] - sigma_y, with the constraint c1+c2+c3=1 when sigma_y equals the tensile yield stress.[^R0043]
- Three experiments (uniaxial tension, uniaxial compression, and torsion/pure shear) are needed to determine the GYS coefficients c1, c2, c3 and sigma_y.[^R0043]
- GYS can recover the Drucker, Cazacu-Barlat, and Hosford (order m up to 6) yield surfaces by choosing coefficients appropriately; Hosford order m=6 gives exact match.[^R0043]
- Hosford yield functions of order m above 10 lose uniqueness in practical numerical solutions, while GYS gives a unique plane strain solution a = sigma2/sigma1 = 0.5 for multiple orders.[^R0043]

# Equations

- $f=\sigma_{vm}\left[c_1+c_2\cos 3\vartheta+c_3\cos^2 3\vartheta\right]-\sigma_y\le 0$ — GYS yield function; c1,c2,c3 are material coefficients (functions of hardening), sigma_y the yield stress, vartheta the Lode angle.[^R0043]
- $c_1+c_2+c_3=1,\quad c_1-c_2+c_3=\frac{\sigma_t}{\sigma_c},\quad c_1=\frac{\sigma_t}{\sqrt{3}\sigma_s}$ — Coefficient conditions from uniaxial tension, uniaxial compression and pure shear; sigma_t, sigma_c, sigma_s are tensile, compressive and shear yield stresses.[^R0043]

# Related concepts

- [lode parameter](/formability_failure/lode-parameter.md)
- [tension-compression asymmetry](/plasticity/tension-compression-asymmetry.md)
- [hosford yield function](/plasticity/hosford-yield-function.md)
- [cazacu-barlat yield function](/plasticity/cazacu-barlat-yield-function.md)
- [drucker yield function](/plasticity/drucker-yield-function.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 43, 49, 53, 55, 57, 61, 62, 63, 64
