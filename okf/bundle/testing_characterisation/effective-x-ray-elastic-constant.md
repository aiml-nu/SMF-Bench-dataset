---
type: Property
title: effective x-ray elastic constant
description: Calibrated effective X-ray elastic constant (1+nu)/E (1/2 S2) used to convert XRD lattice strain to stress in textured sheet metal, which varies with texture and plastic strain.
tags:
- x-ray diffraction
- elastic constant
- residual stress
- texture
- calibration
- aluminium sheet
aliases:
- effective X-ray elastic constant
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
The effective X-ray elastic constant is the diffraction elastic constant, written (1+nu)/E or 1/2 S2, that converts XRD lattice strain into stress. It is obtained by calibration against uniaxial test data rather than taken only from standard values. Its value depends on crystallographic texture and accumulated plastic strain.

# Key facts

### Calibrated values
- For AA5182, the calibrated effective constant (1+nu)/E was about 0.0157 to 0.0186 1/GPa, depending on rolling or transverse direction and prestrain, compared with a literature value of about 0.0171 to 0.0182 1/GPa [^R0106]
- For AA5754-O, the effective constant varied with plastic strain within measurement uncertainty, so a single average value per direction (RD and TD) was used after biaxial straining [^R0291]

### Calibration method
- The slope of XRD lattice strain versus load-cell stress was fitted using only points along the hardening curve, because the standard ASTM E1426 procedure only uses elastic strains [^R0106]

### Causes of variation
- Differences in the effective constants are attributed to texture and accumulated plastic strain effects [^R0106]
- The notes for AA5754-O show no measurable plastic-strain dependence within uncertainty, which differs from the AA5182 attribution [^R0106][^R0291]

# Equations
- $\frac{1+\nu}{E}$ : effective X-ray elastic constant in 1/GPa, where $\nu$ is Poisson's ratio and $E$ is Young's modulus; $\frac{1}{2}S_2$ is the equivalent diffraction notation given in the notes [^R0106]

# Practical guidance
- Calibrate the diffraction elastic constant with uniaxial tests on the same material and direction, fitting along the hardening curve when plastic strain is present [^R0106]
- For biaxially strained sheet where the constant does not change with plastic strain, a single average per rolling (RD) and transverse (TD) direction may be used [^R0291]

# Related concepts

- [x-ray diffraction stress measurement](/testing_characterisation/x-ray-diffraction-stress-measurement.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [plastic strain](/plasticity/plastic-strain.md)

[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 5, 6
[^R0291]: Crystal plasticity analysis of constitutive behavior of 5754 aluminum sheet deformed along bi-linear strain paths (2012), p. 3, 4
