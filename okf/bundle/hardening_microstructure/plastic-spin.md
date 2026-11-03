---
type: Phenomenon
title: plastic spin
description: Skew-symmetric part of the plastic velocity gradient that rotates grains and is the main cause of grain reorientation (texture evolution) during plastic deformation.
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

Skew-symmetric part of the plastic velocity gradient that rotates grains and is the main cause of grain reorientation (texture evolution) during plastic deformation.

# Key facts

- The plastic spin is the main cause of grain reorientation during deformation, and grain orientation rate equals plastic spin times orientation.[^R0105]
- The aggregate plastic spin is obtained by averaging the grain plastic spin over the orientation distribution function.[^R0105]
- The plastic spin is expressed through the structure tensor and plastic rate of deformation, with the fitted constant lambda_g linking the two.[^R0105]

# Equations

- $\dot{\omega}=w^p\omega$ — Grain orientation rate driven by plastic spin w^p acting on orientation omega.[^R0105]
- $w^p = \frac{1}{\lambda_g}\left(a d^p - d^p a\right)$ — Plastic spin; a structure tensor, d^p plastic rate of deformation, lambda_g fitted constant tied to the angle between active slip systems.[^R0105]

# Related concepts

- [structure tensor](/hardening_microstructure/structure-tensor.md)
- [orientation distribution function](/hardening_microstructure/orientation-distribution-function.md)
- [anisotropic plasticity flow rule](/plasticity/anisotropic-plasticity-flow-rule.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 10, 19, 27, 30
