---
type: Property
title: deformation mode
description: Deformation mode classifies the local in-plane strain state (uniaxial tension, plane strain, biaxial tension) by the minor-to-major strain ratio, which governs strain-induced martensite transformation.
tags:
- deformation mode
- strain path
- plane strain
- uniaxial tension
- biaxial tension
- martensite transformation
sources:
- id: R0289
  resource: /references/R0289.md
  title: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Deformation mode is the stress-strain state imposed during forming, such as uniaxial tension, plane strain or biaxial tension. It is classified by the ratio of minor to major in-plane strain and governs strain-induced transformation and local properties. The mode therefore controls how much austenite transforms to martensite during forming.

# Key facts

### Classification
- Deformation mode is characterized by R1 = minor strain / major strain, with R1 = -0.5 for uniaxial tension, 0 for plane strain, and 1 for equibiaxial tension. [^R0289]

### Transformation behaviour
- Uniaxial and biaxial tension facilitate martensite transformation more than plane strain, which gives the least transformation. [^R0289]
- Under linear strain paths at similar effective strain (0.079 to 0.133), uniaxial tension gave the largest RAVF decrease (53%), biaxial tension 19%, and plane strain only 11%. [^R0289]
- A plane strain under pure bending deformation mode retains more austenite than other modes. [^R0289]

# Equations
- $R1 = \varepsilon_{minor} / \varepsilon_{major}$, where $\varepsilon_{minor}$ is the minor in-plane strain and $\varepsilon_{major}$ is the major in-plane strain. R1 = -0.5 for uniaxial tension, 0 for plane strain, 1 for equibiaxial tension. [^R0289]

# Practical guidance
- Switching local die geometry from plane strain to biaxial deformation can raise transformation induced martensite for strength without significantly affecting part function. [^R0289]
- Plane strain under pure bending may suit stamping where higher retained austenite is wanted. [^R0289]

# Related concepts

- [strain path](/formability_failure/strain-path.md)
- [strain induced martensite transformation](/hardening_microstructure/strain-induced-martensite-transformation.md)
- [die geometry](/tooling_equipment/die-geometry.md)
- [retained austenite volume fraction](/hardening_microstructure/retained-austenite-volume-fraction.md)
- [plane strain](/plasticity/plane-strain.md)
- [biaxial tension](/plasticity/biaxial-tension.md)

[^R0289]: Deformation mode and strain path dependence of martensite phase transformation in a medium manganese TRIP steel (2018), p. 1, 5, 6, 9, 12
