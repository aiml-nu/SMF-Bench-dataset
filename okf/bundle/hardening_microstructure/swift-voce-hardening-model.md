---
type: Model
title: swift-voce hardening model
description: Phenomenological isotropic hardening law combining a Swift power-law term and a Voce saturation term, identified from monotonic tests and used to predict DP600 flow curves.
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

Phenomenological isotropic hardening law combining a Swift power-law term and a Voce saturation term, identified from monotonic tests and used to predict DP600 flow curves.

# Key facts

- For DP600, the Swift-Voce model was identified using only the monotonic stress-strain curve; reverse shear curves were used solely for comparison.[^R0277]
- The Swift-Voce model predicts the monotonic flow curve well but does not describe reverse shear (strain-path change) behaviour, so kinematic hardening or more physically based models are needed for such paths.[^R0277]

# Related concepts

- [strain path change](/hardening_microstructure/strain-path-change.md)
- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [teodosiu-hu hardening model](/hardening_microstructure/teodosiu-hu-hardening-model.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 3
