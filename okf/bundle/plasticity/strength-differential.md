---
type: Property
title: strength differential
description: The strength differential quantifies tension-compression yield asymmetry as a normalised difference between tensile and compressive yield stresses.
tags:
- strength differential
- yield asymmetry
- tension-compression
- yield stress
- titanium
- martensitic steel
sources:
- id: R0063
  resource: /references/R0063.md
  title: Another perspective on elastic and plastic anisotropy of textured metals
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
- id: R0502
  resource: /references/R0502.md
  title: 'Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The strength differential (SD) is a normalised difference between compressive and tensile yield stresses, used to quantify tension-compression asymmetry in yielding. It is normalised by the mean yield strength, so it reflects pressure sensitivity of yield. Different sources write the same quantity with different sign conventions and factors of two, and the notes give both forms below.

# Key facts

### Definition and magnitude
- The strength differential is defined as SDY = 2(sigma_t - sigma_c)/(sigma_t + sigma_c), where sigma_t and sigma_c are tensile and compressive yield stresses [^R0063]
- An alternative form uses SD = (sigma_c - sigma_t)/((sigma_c + sigma_t)/2), with sigma_c and sigma_t as compressive and tensile yield strengths [^R0455]
- The two forms differ in sign convention and normalisation, so their numerical values are not directly interchangeable [^R0063][^R0455]
- Martensitic high strength steels AISI 4310 and 4330 show strength differential values of 0.05 to 0.07 [^R0455]
- HY-80 steel shows a strength differential of about 0.01 to 0.02 [^R0455]
- Mild steels show strength differential values near zero [^R0455]

### Titanium and alloy observations
- Asymmetric yielding in tension and compression is a known characteristic of titanium, and a Bauschinger-type effect has also been reported [^R0502][^R0502]
- At room temperature the compressive initial yield stress of alloy 2 is higher than the tensile initial yield stress, indicating yielding asymmetry [^R0502]
- At 400 °C the strength differential in the 90° direction is minute [^R0502]

# Equations
- $SD_Y = \frac{2(\sigma_t-\sigma_c)}{\sigma_t+\sigma_c}$, strength differential, where $\sigma_t$ is tensile yield stress and $\sigma_c$ is compressive yield stress [^R0063]
- $SD = \frac{\sigma_c-\sigma_t}{(\sigma_c+\sigma_t)/2}$, strength differential, where $\sigma_c$ and $\sigma_t$ are compressive and tensile yield strengths [^R0455]

# Practical guidance
- Report the strength differential together with its defining equation, because the sign convention and normalisation differ between sources [^R0063][^R0455]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [body centred cubic metal low temperature friction stress](/hardening_microstructure/body-centred-cubic-metal-low-temperature-friction-stress.md)
- [yield locus](/plasticity/yield-locus.md)
- [yield stress](/plasticity/yield-stress.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [yield criterion](/plasticity/yield-criterion.md)

[^R0063]: Another perspective on elastic and plastic anisotropy of textured metals (2021), p. 5
[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 242, 243
[^R0502]: Thermo-mechanical sheet metal forming of aero engine components in Ti-6Al-4V, Part 1: Material characterisation (2013), p. 2, 8, 10
