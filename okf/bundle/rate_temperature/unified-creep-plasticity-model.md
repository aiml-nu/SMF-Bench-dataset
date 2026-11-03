---
type: Model
title: unified creep plasticity model
description: Rate-dependent plastic flow law in which the plastic strain-rate magnitude follows a hyperbolic sine function of a plastic potential, with temperature-dependent rate sensitivity.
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

Rate-dependent plastic flow law in which the plastic strain-rate magnitude follows a hyperbolic sine function of a plastic potential, with temperature-dependent rate sensitivity.

# Key facts

- The function f(theta) sets the strain rate at which the model transitions from rate-independent to rate-dependent behaviour.[^R0105]
- The rate sensitivity exponent n is temperature dependent.[^R0105]
- No yield surface is defined; the plastic potential function gives the direction of plastic flow.[^R0105]

# Equations

- $\|d^p\|=\sqrt{\tfrac{2}{3}}\,f(\theta)\,(\sinh\Phi)^{n(\theta)}$ — Magnitude of plastic strain rate; f(theta) rate transition function, n(theta) temperature-dependent rate sensitivity, Phi plastic potential.[^R0105]
- $\Phi=\left(\frac{\sigma_{eq}}{\bar{\chi}\bar{\kappa}+Y_0}\right)^{-1}$ — Plastic potential; sigma_eq equivalent stress, chi-bar directional distortion, kappa-bar dislocation density term, Y0 initial yield-like resistance.[^R0105]

# Related concepts

- [back stress](/hardening_microstructure/back-stress.md)
- [directional distortion](/hardening_microstructure/directional-distortion.md)
- [structure tensor](/hardening_microstructure/structure-tensor.md)
- [plastic spin](/hardening_microstructure/plastic-spin.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 31
