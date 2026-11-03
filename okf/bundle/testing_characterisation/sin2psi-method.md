---
type: Operation
title: sin squared psi method
description: The sin2psi method is the most common standard X-ray diffraction technique for residual stress, deriving in-plane stress from the slope of lattice strain or spacing versus sin squared psi measured at several tilt angles.
tags:
- x-ray diffraction
- residual stress
- sin2psi
- lattice strain
- biaxial stress
- stress measurement
aliases:
- sin2 psi method
- sin2psi method
sources:
- id: R0309
  resource: /references/R0309.md
  title: Analysis of residual stresses
- id: R0311
  resource: /references/R0311.md
  title: Residual stress and its role in failure
- id: R0313
  resource: /references/R0313.md
  title: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection
- id: R0315
  resource: /references/R0315.md
  title: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The sin2psi method is a standard X-ray diffraction technique for residual stress measurement. Lattice spacing is measured at several specimen tilt angles psi and plotted against sin squared psi. Residual strain is taken from the slope of this linear relation and converted to stress with a biaxial (plane stress) model. It is the most popular and most common XRD stress evaluation approach.[^R0309][^R0315][^R0311][^R0313]

# Key facts

### Measurement and analysis
- Lattice spacing is measured at several tilt angles psi; the residual strain is derived from the slope of fractional change in plane spacing versus sin2psi.[^R0309][^R0313]
- A biaxial stress model converts the strain slope to stress.[^R0309]
- Measurements are typically taken at psi = 0, 30, 45 and 60 degrees, and a least squares regression of strain against sin^2 psi gives the slope.[^R0315]
- Stress may alternatively be derived from an elliptical fit of the data.[^R0313]
- Principal stresses and directions are obtained by repeating the measurement in three directions and applying Mohr's circle under the plane stress assumption.[^R0315]

### Assumptions and limitations
- Using high scattering angles and a range of tilt angles exploits shallow penetration so that biaxial stress can be assumed, and lattice spacing varies linearly with sin^2 psi.[^R0311]
- An oscillatory d versus sin2psi relation indicates an inhomogeneous stress distribution.[^R0309]
- The measured region is not strictly defined, because the irradiated volume changes with tilt.[^R0309]

### Standards and applications
- Japanese standards for X-ray residual stress measurement are based on the sin2psi method and have been extended to ceramics.[^R0313]
- The method has been used to track relaxation of shot peening stresses in a Ni superalloy after elevated temperature exposure.[^R0311]

# Equations
- Lattice strain at tilt psi and azimuth phi: $\varepsilon_{\phi\psi}=\frac{1+\nu}{E}\sigma_{\phi}\sin^2\psi-\frac{\nu}{E}(\sigma_1+\sigma_2)$, where $E$ is Young's modulus, $\nu$ is Poisson's ratio, $\sigma_{\phi}$ is the in-plane stress in direction phi, and $\sigma_1$, $\sigma_2$ are the in-plane principal stresses.[^R0309][^R0315]
- Lattice spacing versus sin2psi: $d_\psi=d_0\left[1+\frac{1+\nu}{E}\sigma_\phi\sin^2\psi-\frac{\nu}{E}(\sigma_{11}+\sigma_{22})\right]$, where $d_\psi$ is the lattice spacing at tilt psi and $d_0$ is the stress-free lattice spacing.[^R0309]
- Note: the last relation is a reconstructed form of the standard expression, since the source equations are not fully legible.[^R0315]

# Related concepts

- [x-ray diffraction residual stress measurement](/testing_characterisation/x-ray-diffraction-residual-stress-measurement.md)
- [plane stress](/plasticity/plane-stress.md)
- [grazing incidence x-ray diffraction](/testing_characterisation/grazing-incidence-x-ray-diffraction.md)
- [shot peening](/springback_residual/shot-peening.md)
- [x-ray diffraction](/testing_characterisation/x-ray-diffraction.md)
- [lattice strain](/testing_characterisation/lattice-strain.md)
- [mohr circle](/plasticity/mohr-circle.md)

[^R0309]: Analysis of residual stresses (2012), p. 3, 4
[^R0311]: Residual stress and its role in failure (2007), p. 13, 14
[^R0313]: A Review of Residual Stress Measurement Methods - A Guide to Technique Selection (2001), p. 31, 32
[^R0315]: Understanding the Effect of Residual Stresses on Surface Integrity and How to Measure Them by a Non-Destructive Method (2008), p. 3, 10, 11, 12
