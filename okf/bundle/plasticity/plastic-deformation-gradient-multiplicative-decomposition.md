---
type: Model
title: plastic deformation gradient multiplicative decomposition
description: Kinematic framework splitting the total deformation gradient into elastic, plastic and damage parts so that plastic and damage deformations act on different configurations.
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

Kinematic framework splitting the total deformation gradient into elastic, plastic and damage parts so that plastic and damage deformations act on different configurations.

# Key facts

- In the proposed finite strain model the deformation gradient is decomposed as F = Fe Fd Fp, with Fp the plastic distortion, Fd the damage tensor, and Fe the elastic part.[^R0407]
- The elastic part of free energy is additively combined with a hardening part, and the stress derived from it is potential-based through the Clausius-Duhem inequality.[^R0407]

# Equations

- $F=F^e F^d F^p$ — Multiplicative decomposition of deformation gradient into elastic Fe, damage Fd and plastic Fp parts.[^R0407]

# Related concepts

- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)
- [anisotropic damage](/formability_failure/anisotropic-damage.md)
- [clausius-duhem inequality](/plasticity/clausius-duhem-inequality.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 326, 327, 331
