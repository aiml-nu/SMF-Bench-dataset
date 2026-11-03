---
type: Property
title: directional distortion
description: Scalar factor in the plastic potential that depends on the angle between the deviatoric stress and the structure tensor, capturing texture-dependent flow resistance.
tags: []
sources:
- id: R0105
  resource: /references/R0105.md
  title: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Scalar factor in the plastic potential that depends on the angle between the deviatoric stress and the structure tensor, capturing texture-dependent flow resistance.

# Key facts

- The directional distortion is written as a cosine series in the angle between the stress-like tensor and the structure tensor, with four fitting coefficients a1 to a4.[^R0105]
- The angle is computed from the normalised inner product of the stress-like tensor xi and the structure tensor a.[^R0105]

# Equations

- $\bar{\chi}=1+a_1\cos\bar{\eta}+a_2\cos2\bar{\eta}+a_3\cos3\bar{\eta}+a_4\cos4\bar{\eta}$ — Directional distortion as cosine series; a1-a4 coefficients, eta-bar angle between xi and a.[^R0105]

# Related concepts

- [unified creep plasticity model](/rate_temperature/unified-creep-plasticity-model.md)
- [structure tensor](/hardening_microstructure/structure-tensor.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 31
