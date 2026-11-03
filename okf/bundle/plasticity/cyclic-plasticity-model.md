---
type: Model
title: cyclic plasticity model
description: Time-dependent plasticity model in which the yield surface both translates (kinematic hardening) and expands or contracts (isotropic hardening) under cyclic loading, based on von Mises criteria.
tags: []
sources:
- id: R0364
  resource: /references/R0364.md
  title: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Time-dependent plasticity model in which the yield surface both translates (kinematic hardening) and expands or contracts (isotropic hardening) under cyclic loading, based on von Mises criteria.

# Key facts

- Under monotonic loading the yield surface only expands or contracts (isotropic hardening or softening), whereas under cyclic loading it also translates in stress space (kinematic hardening or softening).[^R0364]
- Combined isotropic and kinematic hardening is appropriate for modeling plastic-deformation-related damage in reactor steel under cyclic loading.[^R0364]
- Within a single cycle kinematic hardening dominates plastic deformation, and most of this intra-cycle hardening is recovered on stress reversal (Bauschinger effect); inter-cycle remnant plastic deformation causes expansion or contraction of the yield surface.[^R0364]
- The proposed model uses a pressure-independent J2 (von Mises) yield function with back stress representing the intra-cycle memory effect.[^R0364]

# Equations

- $f(\sigma^j_i - \alpha^j_i) = \sigma^j_i - \alpha^j_i \text{ (von Mises form)}, \quad \sqrt{\tfrac{3}{2}(\sigma^{dev}-\alpha^{dev}):(\sigma^{dev}-\alpha^{dev})} - \sigma_{y,i} = 0$ — Yield function: equivalent von Mises stress of the stress minus back stress compared with the cyclic yield stress sigma_y,i of cycle i; alpha is back stress, dev denotes deviatoric part.[^R0364]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [offset yield stress](/testing_characterisation/offset-yield-stress.md)
- [elastic modulus](/plasticity/elastic-modulus.md)

[^R0364]: Tensile and Fatigue Testing and Material Hardening Model Development for 508 LAS Base Metal and 316 SS Similar Metal Weld under In-air and PWR Primary Loop Water Conditions (2015), p. 21, 22
