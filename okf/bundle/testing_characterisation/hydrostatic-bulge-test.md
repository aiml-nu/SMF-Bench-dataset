---
type: Test Method
title: hydrostatic bulge test
description: A fluid-pressure test in which a clamped circular sheet is bulged to give equal biaxial strains at the pole and stress-strain data at large strains.
tags:
- bulge test
- hydrostatic bulge
- biaxial strain
- sheet metal
- stress-strain
- formability
sources:
- id: R0412
  resource: /references/R0412.md
  title: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The hydrostatic bulge test bulges a clamped circular sheet by fluid pressure through a circular die aperture. At the pole the stresses and strains are equal biaxially, so the test gives the stress-strain response to larger strains than uniaxial tension allows. It is used to characterise low-ductility materials with little strain hardening.[^R0412]

# Key facts

### Strain range and purpose
- The test characterises sheet stress-strain response to larger strains than uniaxial tension, which is limited to lower strain values.[^R0412]
- It can reach larger limit strains than uniaxial tension before failure, giving stress-strain data for low-ductility materials with little strain hardening.[^R0412]

### Strain and stress state
- At the pole of a fluid-pressure bulge with plane stress, sigma_theta equals sigma_phi and the thickness strain is -2 times the in-plane strain.[^R0412]
- In a frictionless hydrostatic bulge the surface strains are equal at the pole (beta equal to 1) and strain is maximum at the pole, decreasing away from it.[^R0412]
- At the clamped edge the circumferential strain is zero while the meridional strain has a finite value.[^R0412]
- In a hydrostatic bulge the effective stress equals sigma_phi and the effective strain equals -epsilon_t.[^R0412]

### Instability
- The pressure can peak at dP equal to 0; for a sheet acting as a load-carrying member the maximum pressure point is the deciding instability criterion, which may come before the forming limit strain is reached.[^R0412]

# Equations
- Effective stress and strain at the pole: $\bar\sigma = \sigma_\phi$ and $\bar\varepsilon = 2\varepsilon_\phi = -\varepsilon_t$, where $\sigma_\phi$ is the meridional stress, $\varepsilon_\phi$ the meridional strain and $\varepsilon_t$ the thickness strain.[^R0412]
- Membrane stresses for a spherical-type bulge with alpha equal to 1: $\sigma_\phi=\sigma_\theta=\frac{P\rho}{2t}$, where $P$ is pressure, $\rho$ is the radius of curvature and $t$ is sheet thickness.[^R0412]
- Approximate bulge pressure: $P=\frac{\bar\sigma\,t_0 a^2}{h\rho^2}$, where $\bar\sigma$ is the effective flow stress, $t_0$ the initial thickness, $a$ the clamped radius, $h$ the dome height and $\rho$ the radius of curvature.[^R0412]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [stress strain curve](/plasticity/stress-strain-curve.md)
- [forming limit diagram](/formability_failure/forming-limit-diagram.md)
- [biaxial stretching](/formability_failure/biaxial-stretching.md)
- [necking](/formability_failure/necking.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0412]: Mechanics of Sheet Metal Forming (NPTEL course playlist, NOC) (2024), p. 248, 249, 250, 251, 252, 253, 254
