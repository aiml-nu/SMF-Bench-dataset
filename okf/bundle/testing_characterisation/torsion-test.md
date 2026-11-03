---
type: Test Method
title: torsion test
description: The torsion test twists a specimen to produce pure shear, yielding shear stress-strain data, flow curves at large strains, and observations of instability.
tags:
- torsion test
- shear stress
- shear strain
- flow curve
- pure shear
- thin-walled tube
sources:
- id: R0040
  resource: /references/R0040.md
  title: 'Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements'
- id: R0044
  resource: /references/R0044.md
  title: 'Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter)'
- id: R0339
  resource: /references/R0339.md
  title: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The torsion test applies twist to a specimen, typically a cylindrical or thin-walled tubular one, to produce pure shear. It is one of the methods used to determine flow curves and to obtain shear stress versus shear strain data, including for calibrating anisotropic models [^R0044][^R0040][^R0339]. Strains are computed from the twist angle, the gauge radius and the gauge length [^R0339].

# Key facts

### Strain and loading
- Shear strain at the gauge surface is gamma = r theta / L, with r the gauge radius, L the gauge length and theta the twist angle in radians [^R0339].
- Specimens were twisted at 1 revolution per minute over a 1.5 inch gauge length, giving a shear strain rate of 0.6284 per minute [^R0339].
- A surface strain noise check showed strains within about 6 percent of the average [^R0040].

### Specimen geometry
- Torsion specimens had a 1.27 mm wall thickness and a 24.13 mm uniform gauge section [^R0040].

### Stress
- Shear stress in the thin-walled tube is torque divided by mean radius times cross-sectional area [^R0040].

### Ductility and instability
- Torsion ductility decreases with zinc content, and the strength of instability peaks rises sharply near the solubility limit [^R0339].
- Torsion total strain to failure is less than tensile total strain at the same composition [^R0339].

# Equations
- $\sigma_{xy} = \frac{T}{rA}$, shear stress in a thin-walled tube, where $\sigma_{xy}$ is shear stress, $T$ is applied torque, $r$ is mean radius and $A$ is cross-sectional area [^R0040].
- $\gamma = \frac{r\,\theta}{L}$, shear strain at the specimen surface, where $\gamma$ is shear strain, $r$ is gauge radius, $\theta$ is twist angle in radians and $L$ is gauge length [^R0339].

# Practical guidance
- Strains should be checked against the surface average, as a noise check showed values within about 6 percent of the average [^R0040].

# Related concepts

- [stereo digital image correlation](/testing_characterisation/stereo-digital-image-correlation.md)
- [incremental plasticity](/plasticity/incremental-plasticity.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [pure shear](/formability_failure/pure-shear.md)
- [plastic instability](/formability_failure/plastic-instability.md)
- [stress gradient](/formability_failure/stress-gradient.md)

[^R0040]: Parameter Estimation and Application of Anisotropic Yield Criteria for Cylindrical Aluminum Extrusions: Theoretical Developments and Stereo DIC Measurements (2021), p. 7, 10, 14
[^R0044]: Formability of Metallic Materials: Plastic Anisotropy, Formability Testing, Forming Limits (front matter) (2000), p. 9
[^R0339]: The Effect of Degree of Saturation of Terminal Solid Solutions on Susceptibility to Plastic Instability in Pure Shear (1971), p. 29, 31, 59, 60
