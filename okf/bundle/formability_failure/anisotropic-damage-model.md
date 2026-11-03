---
type: Model
title: anisotropic damage model
description: Continuum damage model using a damage tensor and strain equivalence to represent direction dependent damage growth and failure.
tags: []
sources:
- id: R0055
  resource: /references/R0055.md
  title: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Continuum damage model using a damage tensor and strain equivalence to represent direction dependent damage growth and failure.

# Key facts

- The modified Lemaitre anisotropic damage model was extended with a fourth-order MIAD tensor and a scalar orientation function to include material induced anisotropy phenomenologically.[^R0055]
- Six MIAD parameters were required; three scalars were set to 1 because direction dependent damage measurements were not made, and the orientation function parameters were fitted to tensile tests at 0, 45 and 90 degrees to rolling direction.[^R0055]
- The model reproduced post-localisation stress strain curves but not failure strain because damage initiation and critical damage were the same in all directions.[^R0055]

# Equations

- $\dot{D} = \left(\frac{\tilde{R}_v \, \tilde{\sigma}_{eq}}{E} \cdot C \cdots\right) $ — Damage evolution rate scaled by a triaxiality factor, Young's modulus, a MIAD tensor A and a strain-rate dependent parameter, with C an orientation-dependent scalar; written schematically because the source equation is garbled.[^R0055]

# Related concepts

- [material induced anisotropic damage](/formability_failure/material-induced-anisotropic-damage.md)
- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)

[^R0055]: Advanced Failure Prediction Methods in Sheet Metal Forming - 5th Forming Technology Forum Zurich 2012 Proceedings (2012), p. 33, 34
