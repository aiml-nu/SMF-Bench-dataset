---
type: Phenomenon
title: biaxial tension
description: Biaxial tension is a stress or strain state in which a sheet is stretched equally in two in-plane directions, typically giving higher flow stress and stronger martensite transformation than uniaxial tension.
tags:
- biaxial tension
- flow curve
- trip steel
- martensite transformation
- anisotropy
- sheet metal
sources:
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Biaxial tension is a deformation state in which a sheet is stretched in two in-plane directions, with positive in-plane strains. It is the stress state in which the sheet is stretched equally in both directions. Its response differs from uniaxial tension and is used to probe flow behaviour and phase transformation.

# Key facts

### Flow curve behaviour
- For killed steel, the balanced biaxial curve lay above the uniaxial curves, and the orthotropic theory predicted this correctly [^R0455].
- For annealed rim steel with average r = 0.38, the measured biaxial curve lay above the uniaxial curves, while the orthotropic prediction fell well below them [^R0455].

### Martensite and austenite transformation
- Biaxial tension is more effective than plane strain or uniaxial tension for austenite transformation at comparable effective strain when following a bilinear strain path with slow initial major strain rise [^R0289].
- Biaxial tension gives strong martensite transformation in medium Mn TRIP steel [^R0289].

# Practical guidance
- Where the model underpredicts the biaxial curve, as for annealed rim steel, the orthotropic theory should not be relied on for biaxial flow stress without checking against measured data [^R0455].

# Related concepts

- [deformation mode](/plasticity/deformation-mode.md)
- [strain path](/formability_failure/strain-path.md)
- [hydraulic bulge test](/testing_characterisation/hydraulic-bulge-test.md)
- [r-value](/plasticity/r-value.md)
- [m-value](/plasticity/m-value.md)

[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 8, 10
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 74, 75
