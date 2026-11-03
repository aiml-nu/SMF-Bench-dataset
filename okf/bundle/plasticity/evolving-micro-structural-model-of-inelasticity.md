---
type: Model
title: evolving micro-structural model of inelasticity
description: Rate- and temperature-dependent physically based plasticity model using two internal state variables (isotropic and kinematic hardening), modified here for texture anisotropy.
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

Rate- and temperature-dependent physically based plasticity model using two internal state variables (isotropic and kinematic hardening), modified here for texture anisotropy.

# Key facts

- The EMMI model uses two internal state variables, one for isotropic hardening tied to statistically stored dislocations and one for kinematic back-stress tied to geometrically necessary dislocations.[^R0105]
- The equivalent plastic strain rate uses a sinh law with rate constants f(theta) and m(theta) and initial yield stress Y0.[^R0105]

# Equations

- $\dot{\bar\epsilon}^p = f(\theta)\sinh\left(\frac{\sigma_{eq}}{\kappa+Y_0}\right)^{\frac{1}{m(\theta)}}$ — Plastic flow rule; sigma_eq equivalent stress, kappa isotropic hardening variable, Y0 initial yield stress, f and m temperature-dependent rate constants.[^R0105]

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [anisotropic plasticity flow rule](/plasticity/anisotropic-plasticity-flow-rule.md)
- [structure tensor](/hardening_microstructure/structure-tensor.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 5, 6, 7
