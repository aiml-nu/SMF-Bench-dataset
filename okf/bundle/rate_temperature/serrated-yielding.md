---
type: Phenomenon
title: serrated yielding
description: Serrated yielding is discontinuous, jerky plastic flow in stress-strain curves caused by dynamic strain aging (the Portevin-Le Chatelier effect).
tags:
- serrated yielding
- portevin-le chatelier
- dynamic strain aging
- strain rate sensitivity
- aa5182
- alloy 718
sources:
- id: R0106
  resource: /references/R0106.md
  title: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal
- id: R0451
  resource: /references/R0451.md
  title: Springback prediction and validation in hot forming of a double-curved component in alloy 718
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Serrated yielding is discontinuous, or jerky, stress-strain behaviour seen in uniaxial tension, also called the Portevin-Le Chatelier effect. It is caused by dynamic strain aging and appears as serrations or load drops at constant strain rate. It is linked to negative strain rate sensitivity in some alloys.[^R0451][^R0106]

# Key facts

### Appearance and deformation
- Serrated yielding shows as serrations or load drops in stress-strain curves at constant strain rate.[^R0451]
- The serrations appear as deformation bands propagating along the gauge length.[^R0451]
- In alloy 718, serrated yielding was accompanied by an audible sound at all temperatures where it was observed.[^R0451]

### Material behaviour
- AA5182 shows serrated flow in uniaxial tests, indicating a negative strain rate sensitivity.[^R0106]
- For AA5182, stresses recorded during holds lie on the lower edge of the serrated curve.[^R0106]

### Effects on measurement and modelling
- Serrated yielding contributes to scatter in the measured stress values between specimens.[^R0106]
- Serrations prevent smooth input data for FE simulation, so mean flow curves were smoothed with a spline function.[^R0451]

# Practical guidance
- Mean flow curves containing serrations were smoothed with a spline function before use as FE input data.[^R0451]

# Related concepts

- [power law hardening](/hardening_microstructure/power-law-hardening.md)
- [x-ray diffraction stress measurement](/testing_characterisation/x-ray-diffraction-stress-measurement.md)
- [dynamic strain aging](/rate_temperature/dynamic-strain-aging.md)
- [flow curve](/hardening_microstructure/flow-curve.md)
- [formability](/formability_failure/formability.md)

[^R0106]: A Method for Direct Measurement of Multiaxial Stress-Strain Curves in Sheet Metal (2007), p. 4, 5
[^R0451]: Springback prediction and validation in hot forming of a double-curved component in alloy 718 (2021), p. 3, 4, 6, 12, 16
