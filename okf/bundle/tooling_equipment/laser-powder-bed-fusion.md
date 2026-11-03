---
type: Process
title: laser powder bed fusion
description: Laser powder bed fusion is an additive manufacturing process that builds metal parts layer by layer by selectively melting powder with a laser, producing direction-dependent mechanical properties.
tags:
- additive manufacturing
- laser powder bed fusion
- sls316l
- anisotropy
- yield strength
- build orientation
sources:
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Laser powder bed fusion (LPBF) is an additive manufacturing process that builds parts layer by layer from metal powder by selectively melting it with a laser. The printed microstructure varies with build orientation, which introduces directional dependence of plasticity and yield strength. [^R0100]

# Key facts

### Anisotropy and orientation
- LPBF-printed SS316L specimens built in three different orientations showed directional differences in plasticity caused by microstructural variation. [^R0100]
- LPBF-printed SS316L showed directional dependencies in yield strength, with Z-oriented specimens exhibiting the lowest mechanical performance. [^R0100]
- Vertically (Z) printed SS316L shows lower tensile properties than horizontal printing because loading perpendicular to layers weakens metallurgical bonds between layers. [^R0100]

### Process-induced effects
- LPBF introduces residual stresses, anisotropic mechanical properties and microstructure variations that significantly influence yield strength and ductility of SS316L. [^R0100]
- Printing parameters such as power source, scan pattern, layer thickness, hatch distance, scanning speed and build orientation are expected to affect the yield surface of printed materials. [^R0100]

### Example equipment
- The Renishaw AM 250 LPBF system used in the study has a 200 W fibre laser with 70 µm focal diameter and 1070 nm wavelength, and a 250 × 250 mm build area up to 365 mm deep. [^R0100]

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [yield surface](/plasticity/yield-surface.md)
- [build orientation](/quality_defects/build-orientation.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)
- [texture analysis](/testing_characterisation/texture-analysis.md)
- [residual stress](/springback_residual/residual-stress.md)
- [yield strength](/plasticity/yield-strength.md)

[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 11, 13, 174, 176, 178, 197
