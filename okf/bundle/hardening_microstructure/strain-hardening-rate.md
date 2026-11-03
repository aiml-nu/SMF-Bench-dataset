---
type: Property
title: strain hardening rate
description: Strain hardening rate is the slope of the true stress-strain curve (flow stress increase with strain), used to characterise work hardening of steels during plastic deformation.
tags:
- strain hardening
- work hardening
- true stress-strain
- TRIP steel
- flow stress
- austenitic steel
sources:
- id: R0373
  resource: /references/R0373.md
  title: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Strain hardening rate is the rate of increase of flow stress with strain, defined as the slope of the true stress-true strain curve. It is used to characterise the work hardening behaviour of steels during plastic deformation. The rate changes with strain and with microstructure and phase transformation.

# Key facts

### Stages and microstructure
- The plastic deformation of austenitic steel can be divided into four stages based on changes in strain hardening rate [^R0373]
- An interlocked nanostructure gives a higher strain hardening rate at low strain, while a side-by-side nanostructure gives a higher rate at high strain [^R0373]

### TRIP and transformation effects
- In the plastic region, the strain hardening rate decreases continuously and slowly because austenite transforms to martensite (TRIP effect) [^R0373]
- Ni-free steel had a higher strain hardening rate in the early stage, while Ni-bearing steel retained a higher rate at high strain [^R0373]
- In the CG Cu-bearing steel, the strain hardening rate increased from 1089 to 1134 MPa in stage C due to strain-induced transformation and dislocation density growth [^R0373]

### NG/UFG versus CG Cu-bearing steel
- In the NG/UFG Cu-bearing steel the strain hardening rate dropped sharply early, reached a plateau near 1858 MPa over strain 0.02 to 0.05, and fell sharply at necking [^R0373]
- The CG steel plateaued near 1089 MPa [^R0373]

# Equations
- Strain hardening rate: $SHR = \frac{d\sigma_T}{d\varepsilon_T}$, where $\sigma_T$ is true stress (MPa) and $\varepsilon_T$ is true strain [^R0373]

# Related concepts

- [transformation-induced plasticity](/hardening_microstructure/transformation-induced-plasticity.md)
- [mechanical twinning](/hardening_microstructure/mechanical-twinning.md)
- [strain induced martensite transformation](/hardening_microstructure/strain-induced-martensite-transformation.md)
- [trip effect](/hardening_microstructure/trip-effect.md)
- [nano bainite](/hardening_microstructure/nano-bainite.md)
- [crussard-jaoul analysis](/testing_characterisation/crussard-jaoul-analysis.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0373]: Phase Transformation and Strain Hardening Mechanisms in Advanced Engineering Steels (2021), p. 79, 80, 87, 119, 120, 150, 151
