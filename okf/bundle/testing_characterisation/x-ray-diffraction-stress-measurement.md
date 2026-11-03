---
type: Test Method
title: x-ray diffraction stress measurement
description: X-ray diffraction stress measurement determines in-situ sheet stress from elastic lattice strain via sin^2 psi peak shifts, using calibrated effective X-ray elastic constants.
tags:
- x-ray diffraction
- sin2psi
- residual stress
- in-situ measurement
- flow stress
- aluminium sheet
aliases:
- X-ray diffraction stress measurement
sources:
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0291
  resource: /references/R0291.md
  title: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
X-ray diffraction stress measurement infers stress in a deforming sheet from elastic lattice strain, obtained from diffraction peak shifts using the sin^2 psi method. It is applied during interrupted deformation so that in-situ sheet stress can be determined. The method relies on effective X-ray elastic constants that must be calibrated experimentally.

# Key facts

### Measurement depth and yield
- The sin^2 psi technique measures interatomic spacing from diffraction peak shifts in the top ~40 micrometres of aluminium[^R0106]
- Under plastic yield, the through-thickness stress is taken as equal to the surface flow stress[^R0106]

### Measurement procedure
- Stress is measured in the direction of X-ray head tilt; the second (transverse) term is too uncertain, so only one direction is measured per scan[^R0106]
- Multiple sample rotations are used to obtain flow curves in several directions[^R0106]
- Each in-situ measurement interrupts straining for about 90 to 180 seconds[^R0106]
- Interrupted holds were used to measure stresses during deformation in biaxially strained AA5754[^R0291]

### Uncertainty and alignment
- Typical stress uncertainty was 8.7 MPa and macroscopic plastic strain uncertainty 0.5 pct[^R0106]
- Elliptical splitting of the sin^2 psi data signals a misaligned or out-of-focus system[^R0106]
- The collimator-to-surface distance must be accurate within about 200 micrometres[^R0106]

### Elastic constants
- Effective X-ray elastic constants must be calibrated experimentally rather than taken from single-crystal values, because texture and alloying change them[^R0106]
- Effective X-ray elastic constants can vary with plastic prestrain[^R0106]

### Validation
- X-ray stresses in biaxially strained AA5754 were in good agreement with continuous uniaxial tests within the serrated flow variation[^R0291]
- Results were verified with elastic unload-reload cycles kept above 80% of initial yield stress[^R0291]

# Equations
- $\frac{d_\psi - d_0}{d_0} = \left(\frac{1+\nu}{E}\right)\sigma_{11}\sin^2\psi - \frac{\nu}{E}(\sigma_{11}+\sigma_{22}) + \left(\frac{1+\nu}{E}\right)\sigma_{13}\sin 2\psi$, where $d_\psi$ is the interplanar spacing at tilt $\psi$, $d_0$ is the stress-free spacing, $E$ is Young's modulus, $\nu$ is Poisson's ratio, and $\sigma_{ij}$ are stresses in the surface coordinate system; the slope versus $\sin^2\psi$ gives the stress term[^R0106]

# Practical guidance
- Calibrate effective X-ray elastic constants experimentally for the specific material, texture and prestrain rather than using single-crystal values[^R0106]
- Check for elliptical splitting of sin^2 psi data and keep the collimator-to-surface distance accurate within about 200 micrometres[^R0106]
- Verify results with elastic unload-reload cycles kept above 80% of initial yield stress[^R0291]

# Related concepts

- [effective x-ray elastic constant](/testing_characterisation/effective-x-ray-elastic-constant.md)
- [stress strain curve](/plasticity/stress-strain-curve.md)
- [texture](/hardening_microstructure/texture.md)
- [Marciniak cup test](/testing_characterisation/marciniak-cup-test.md)
- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)

[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 2, 3, 4, 5
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 2, 3
