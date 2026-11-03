---
type: Model
title: self-compensation method for hardening models
description: A method that adds scalar compensation terms to the isotropic hardening whenever a kinematic or physically-based hardening feature is added, so that predictions under monotonic loading stay unchanged.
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

A method that adds scalar compensation terms to the isotropic hardening whenever a kinematic or physically-based hardening feature is added, so that predictions under monotonic loading stay unchanged.

# Key facts

- Starting from a satisfactory isotropic hardening, a compensation term is added to the isotropic hardening each time a new kinematic or physically-based feature is included, so that monotonic-loading predictions are preserved.[^R0277]
- The compensation terms are scalar quantities rather than tensorial ones.[^R0277]
- The method uses rate equations for the compensation terms instead of algebraic ones, which allows extension to virtually any hardening model.[^R0277]

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [teodosiu-hu model](/hardening_microstructure/teodosiu-hu-model.md)
- [monotonic loading](/testing_characterisation/monotonic-loading.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 2
