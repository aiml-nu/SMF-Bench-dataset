---
type: Model
title: frederick-armstrong kinematic hardening
description: Nonlinear kinematic hardening model whose added terms can be exactly compensated by algebraic expressions in the isotropic hardening.
tags: []
sources:
- id: R0277
  resource: /references/R0277.md
  title: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Nonlinear kinematic hardening model whose added terms can be exactly compensated by algebraic expressions in the isotropic hardening.

# Key facts

- Algebraic expressions exist in the literature to rigorously compensate the isotropic hardening when Frederick-Armstrong kinematic hardening terms are added.[^R0277]
- The kinematic hardening evolution law described by the back-stress variable is a classical Frederick-Armstrong equation, with several back-stress tensors allowed (two were used in the study).[^R0277]

# Equations

- $\dot{X}_i = c_i\,\dot{\varepsilon}^p\,(\,r_i\,\dot{\varepsilon}^p\text{-based saturation term}\,\ldots)$ — Rate of backstress X_i driven by plastic strain rate, with a dynamic recovery term; c_i and r_i are material parameters (exact form garbled in source)[^R0277]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [self-compensation method for hardening models](/plasticity/self-compensation-method-for-hardening-models.md)
- [teodosiu-hu hardening model](/hardening_microstructure/teodosiu-hu-hardening-model.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 2, 3
