---
type: Model
title: zerilli-armstrong constitutive model
description: Dislocation mechanics based flow stress model for bcc and fcc metals with separate thermal and athermal terms, used in hydrocodes.
tags: []
sources:
- id: R0374
  resource: /references/R0374.md
  title: High strain rate properties of metals and alloys
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Dislocation mechanics based flow stress model for bcc and fcc metals with separate thermal and athermal terms, used in hydrocodes.

# Key facts

- The bcc form assumes the temperature and rate dependence is in the yield stress and the strain hardening is athermal.[^R0374]
- The fcc form assumes the temperature and rate dependence lies mainly in strain hardening, which is controlled by overcoming dislocation intersections.[^R0374]

# Equations

- $\sigma = \sigma_a + zB\exp(-\beta T) + \frac{B_0 \varepsilon_r}{1-\exp(-\varepsilon/\varepsilon_r)}\ldots$ — Zerilli-Armstrong flow stress: sigma_a athermal stress, B, beta, B0, alpha experimental constants, eps_r reference strain for dynamic recovery, T temperature.[^R0374]
- $\sigma_a = \sigma_G + k_e l^{-1/2}$ — Athermal stress: sigma_G shear-modulus dependent stress, k_e microstructural stress intensity, l grain diameter (Hall-Petch term).[^R0374]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [johnson-cook model](/rate_temperature/johnson-cook-model.md)
- [thermal activation strain rate analysis](/rate_temperature/thermal-activation-strain-rate-analysis.md)

[^R0374]: High strain rate properties of metals and alloys (2008), p. 6
