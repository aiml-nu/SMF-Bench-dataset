---
type: Model
title: teodosiu-hu hardening model
description: Microstructure-based hardening model that describes strain-path change phenomena such as the Bauschinger effect, hardening stagnation and resumption, and cross-hardening by splitting dislocation contributions into isotropic and kinematic parts.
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

Microstructure-based hardening model that describes strain-path change phenomena such as the Bauschinger effect, hardening stagnation and resumption, and cross-hardening by splitting dislocation contributions into isotropic and kinematic parts.

# Key facts

- The Teodosiu-Hu model is a microstructure-based model adopted to predict strain-path change hardening phenomena including the Bauschinger effect, hardening stagnation and resumption, and cross-hardening.[^R0277]
- In the model the yield surface size is the sum of an initial yield term, an isotropic term from randomly distributed dislocations, and a term from plane persistent dislocation structures (PPDS) weighted by a fourth-order tensor describing directional strength of the PPDS.[^R0277]
- In the Teodosiu-Hu model the saturation value of the backstress evolution is not a constant material parameter but a function of the internal state variable, which is decomposed into a scalar part for currently active slip systems and a fourth-order tensor part for the latent part of the PPDS.[^R0277]

# Equations

- $Y = \sigma_0 + R + \alpha_{PPDS}\!:\!\,|\,\cdot\,|$ — Yield surface size: initial yield stress plus isotropic hardening from random dislocations plus PPDS contribution (symbols as garbled in the source; R is random-dislocation isotropic hardening, PPDS term weighted by a fourth-order tensor and a material parameter)[^R0277]

# Related concepts

- [bauschinger effect](/hardening_microstructure/bauschinger-effect.md)
- [plane persistent dislocation structure](/hardening_microstructure/plane-persistent-dislocation-structure.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [swift-voce hardening model](/hardening_microstructure/swift-voce-hardening-model.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 3
