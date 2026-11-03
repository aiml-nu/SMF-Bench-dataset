---
type: Model
title: penning constitutive model
description: Empirical viscoplastic relation writing flow stress as yield stress plus hardening and viscous terms, with a decreasing viscous stress allowing negative strain-rate sensitivity.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Empirical viscoplastic relation writing flow stress as yield stress plus hardening and viscous terms, with a decreasing viscous stress allowing negative strain-rate sensitivity.

# Key facts

- To include negative strain-rate sensitivity, the viscous stress in Penning's model is taken as a decreasing function of plastic strain rate in a bounded range, giving an N-shaped stress-strain-rate relation.[^R0407]

# Equations

- $\sigma = \sigma_Y + \sigma_H(\varepsilon^p) + \sigma_V(\dot{\varepsilon}^p)$ — flow stress as sum of yield stress, strain hardening stress and viscous stress depending on plastic strain rate[^R0407]

# Related concepts

- [negative strain-rate sensitivity](/rate_temperature/negative-strain-rate-sensitivity.md)
- [portevin-le chatelier effect](/hardening_microstructure/portevin-le-chatelier-effect.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 358
