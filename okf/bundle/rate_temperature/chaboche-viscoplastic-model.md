---
type: Model
title: chaboche viscoplastic model
description: Viscoplastic strain-rate model in which the rate is a power law of the overstress (yield function) with stress exponent n and rate coefficient A.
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

Viscoplastic strain-rate model in which the rate is a power law of the overstress (yield function) with stress exponent n and rate coefficient A.

# Key facts

- The viscoplastic rate coefficient A has SI unit 1/s and the stress exponent n is dimensionless; a reference stress sigma_ref normalises the overstress.[^R0077]
- The Macaulay brackets are applied to the yield function, so viscoplastic flow occurs only when the effective stress exceeds the yield stress.[^R0077]
- With von Mises effective stress and an associated flow rule, the deviatoric flow tensor is the normalised deviatoric stress, and the effective viscoplastic strain rate is (2/3 times the double contraction of the strain-rate tensor) raised to the power 1/2 times A times (overstress/sigma_ref)^n.[^R0077]
- When kinematic hardening is included, the effective stress is computed from the stress shifted by the back stress.[^R0077]

# Equations

- $\dot{\varepsilon}^{vp}=A\left\langle\frac{F_y}{\sigma_{ref}}\right\rangle^{n}\mathbf{n}_D$ — Viscoplastic strain-rate tensor; A rate coefficient, n stress exponent, sigma_ref reference stress, F_y overstress function, n_D deviatoric flow tensor.[^R0077]
- $F_y=\varphi(\sigma)-\sigma_{ys}$ — Yield function: effective stress minus yield stress; sigma_ys may include isotropic hardening.[^R0077]

# Related concepts

- [perzyna viscoplastic model](/rate_temperature/perzyna-viscoplastic-model.md)
- [creep](/rate_temperature/creep.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [back stress](/hardening_microstructure/back-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 333
