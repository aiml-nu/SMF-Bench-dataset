---
type: Model
title: hershey hosford yield criterion
description: Generalised isotropic criterion with exponent n that interpolates between Tresca and von Mises; n=6 suited FCC polycrystals per Hershey.
tags: []
sources:
- id: R0032
  resource: /references/R0032.md
  title: Yield criteria for anisotropic elasto-plastic metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Generalised isotropic criterion with exponent n that interpolates between Tresca and von Mises; n=6 suited FCC polycrystals per Hershey.

# Key facts

- The exponent n equal to 2 or 4 gives the von Mises criterion, and n equal to 1 or tending to infinity gives Tresca.[^R0032]
- Hershey reported that n equal to 6 gives good predictions for polycrystalline face-centred cubic aggregates.[^R0032]

# Equations

- $|\sigma_1-\sigma_2|^n+|\sigma_2-\sigma_3|^n+|\sigma_3-\sigma_1|^n=2\sigma_0^n$ — Hershey/Hosford criterion; n is the exponent, sigma_i principal stresses, sigma_0 yield stress[^R0032]

# Related concepts

- [tresca yield criterion](/plasticity/tresca-yield-criterion.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0032]: Yield criteria for anisotropic elasto-plastic metals (1995), p. 6, 7
