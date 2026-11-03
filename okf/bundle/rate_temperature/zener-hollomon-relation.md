---
type: Model
title: Zener-Hollomon relation
description: Hyperbolic-sine constitutive model relating hot-forming flow stress to strain rate and temperature via an activation term.
tags: []
sources:
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hyperbolic-sine constitutive model relating hot-forming flow stress to strain rate and temperature via an activation term.

# Key facts

- Zener-Hollomon expresses flow stress for hot forming with a hyperbolic-sine function of strain rate times an exponential of Q/RT.[^R0317]
- Constants can be fitted to hot-forming data with a spreadsheet using a goal seek procedure.[^R0317]

# Equations

- $\sigma = \frac{1}{\alpha}\sinh^{-1}\left[\left(\frac{\dot{\varepsilon}\, e^{Q/RT}}{A}\right)^{1/n}\right]$ — Zener-Hollomon flow stress; alpha, A, n material constants, Q activation energy, R gas constant, T absolute temperature.[^R0317]

# Related concepts

- [constitutive equation](/hardening_microstructure/constitutive-equation.md)
- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [temperature](/rate_temperature/temperature.md)

[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 134, 136
