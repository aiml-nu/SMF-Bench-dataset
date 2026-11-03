---
type: Model
title: generalized maxwell model
description: Prony-series viscoelastic model with an elastic branch and several spring-dashpot branches for time-dependent stress relaxation.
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

Prony-series viscoelastic model with an elastic branch and several spring-dashpot branches for time-dependent stress relaxation.

# Key facts

- The relaxation shear modulus is approximated by a Prony series: a long-term modulus G_inf plus sum of branch moduli Gm times exp(-t/tau_m).[^R0077]
- The instantaneous shear modulus G0 is the sum of the stiffness of all branches and applies when load is applied much faster than the shortest relaxation time.[^R0077]
- Branch viscosity is eta_m = G_m tau_m, so relaxation time is measured experimentally and viscosity is derived from it rather than measured directly.[^R0077]

# Equations

- $\Gamma(t)=G_\infty+\sum_{m=1}^{N}G_m\exp\left(-\frac{t}{\tau_m}\right)$ — Relaxation shear modulus; G_m branch stiffness, tau_m relaxation time.[^R0077]
- $\eta_m=G_m\tau_m$ — Dashpot viscosity of branch m from its stiffness and relaxation time.[^R0077]

# Related concepts

- [standard linear solid model](/rate_temperature/standard-linear-solid-model.md)
- [kelvin-voigt model](/rate_temperature/kelvin-voigt-model.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 255, 256
