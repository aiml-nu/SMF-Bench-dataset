---
type: Model
title: combined isotropic-kinematic hardening
description: Hardening framework combining yield surface expansion and translation; the flow curve is decoupled from kinematic parameters by modelling the monotonic tensile stress directly.
tags: []
sources:
- id: R0096
  resource: /references/R0096.md
  title: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Hardening framework combining yield surface expansion and translation; the flow curve is decoupled from kinematic parameters by modelling the monotonic tensile stress directly.

# Key facts

- When kinematic hardening is added, the isotropic hardening must otherwise be readjusted; modelling the tensile stress directly with a Swift law removes this interference and makes the flow curve independent of kinematic parameters.[^R0096]

# Equations

- $Y=\sigma_{t}-\alpha_{t}$ — Size of yield surface Y equals monotonic tensile flow stress sigma_t minus tensile component alpha_t of the back stress under monotonic tension[^R0096]

# Related concepts

- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [swift hardening law](/hardening_microstructure/swift-hardening-law.md)

[^R0096]: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity (2019), p. 6, 7
