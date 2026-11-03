---
type: Model
title: anisotropic plasticity flow rule
description: Flow rule in which plastic rate is modified by a coaxiality scalar and a direction of plastic flow corrected for texture.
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

Flow rule in which plastic rate is modified by a coaxiality scalar and a direction of plastic flow corrected for texture.

# Key facts

- The modified flow direction N is obtained by normalising a corrected vector combining the stress direction and an anisotropic term.[^R0105]
- The analytic model was compared with uniaxial test data of Aluminum 1100-O at strain rates 0.123 1/s and 1.13 1/s.[^R0105]

# Equations

- $N = \frac{n^T}{\|n^T\|}, \quad n^T = n_\sigma - C_{\sigma\eta} n_A$ — Modified plastic flow direction N; n_sigma stress direction, n_A anisotropic direction correction, C_{sigma eta} ratio of equivalent stress to eta times kappa scaling.[^R0105]

# Related concepts

- [coaxiality term](/plasticity/coaxiality-term.md)
- [structure tensor](/hardening_microstructure/structure-tensor.md)

[^R0105]: Development, Implementation, and Assessment of a Continuum Model of Anisotropic Behavior of Polycrystalline Materials Due to Texture using a Second Order Structure Tensor (2022), p. 9, 12
