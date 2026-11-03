---
type: Model
title: Huber-Mises plasticity
description: Yield criterion and associated flow rule used as the basis of the constitutive model, with plastic multiplier equal to equivalent plastic strain.
tags: []
sources:
- id: R0338
  resource: /references/R0338.md
  title: An analysis of microstructural and thermal softening effects in dynamic necking inception
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Yield criterion and associated flow rule used as the basis of the constitutive model, with plastic multiplier equal to equivalent plastic strain.

# Key facts

- The plastic multiplier coincides with the equivalent plastic strain in Huber-Mises plasticity under an associated flow rule.[^R0338]

# Equations

- $\sigma_y = h(\bar\varepsilon^p)\, p(T)$ — Effective yield stress as product of strain/microstructure hardening function h and temperature function p; eps^p equivalent plastic strain, T temperature[^R0338]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0338]: An analysis of microstructural and thermal softening effects in dynamic necking inception (2015), p. 5, 7, 8
