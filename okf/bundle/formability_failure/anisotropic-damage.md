---
type: Phenomenon
title: anisotropic damage
description: Damage whose effect depends on direction, described by second-order damage tensors and undamaged (fictitious) configurations.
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

Damage whose effect depends on direction, described by second-order damage tensors and undamaged (fictitious) configurations.

# Key facts

- Murakami described anisotropic damage by a symmetric second-order damage tensor whose principal values are void area densities in planes normal to the principal damage directions.[^R0407]
- The effective stress for anisotropic damage uses the damage tensor so that stress amplification depends on direction, and the damage state is typically taken to have orthotropic symmetry.[^R0407]
- Damage in crystal plasticity is essentially anisotropic because different slip systems are activated, and the damage can be described by per-slip-system scalar damage variables.[^R0407]
- Anisotropic damage in the model is described by a symmetric second-order tensor, and the plastic distortion and damage tensor are incompatible.[^R0407]

# Equations

- $\tilde{\sigma}=\frac{1}{2}\left((I-D)^{-1}\sigma+\sigma(I-D)^{-1}\right)$ — Effective stress from Cauchy stress sigma and symmetric damage tensor D; I identity.[^R0407]

# Related concepts

- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)
- [damage variable](/formability_failure/damage-variable.md)
- [effective stress](/plasticity/effective-stress.md)
- [slip system](/plasticity/slip-system.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 322, 323, 339
