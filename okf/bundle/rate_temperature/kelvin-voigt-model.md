---
type: Model
title: kelvin-voigt model
description: Viscoelastic model with a spring in parallel with a damper, where stress depends on strain rate.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Viscoelastic model with a spring in parallel with a damper, where stress depends on strain rate.

# Key facts

- In the Kelvin-Voigt model the viscous stress is computed from the elastic strain rate, so no extra degrees of freedom are needed for an auxiliary strain.[^R0077]
- The relaxation time relates viscosity and shear modulus by eta = tau G.[^R0077]

# Equations

- $\sigma_q=2\eta\dot{\varepsilon}$ — Viscous deviatoric stress from dashpot viscosity eta and strain rate.[^R0077]

# Related concepts

- [generalized maxwell model](/rate_temperature/generalized-maxwell-model.md)
- [standard linear solid model](/rate_temperature/standard-linear-solid-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 259
