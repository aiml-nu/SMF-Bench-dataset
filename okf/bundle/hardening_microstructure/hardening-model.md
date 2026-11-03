---
type: Model
title: hardening model
description: Constitutive models describing how flow stress evolves with plastic strain; key input for predictive sheet metal forming simulation.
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

Constitutive models describing how flow stress evolves with plastic strain; key input for predictive sheet metal forming simulation.

# Key facts

- The hardening model is one of the key ingredients for predictive numerical simulation of sheet metal forming processes.[^R0277]
- Advanced hardening models describe transient plastic behaviour after strain-path changes, but often predict monotonic loading less accurately than isotropic hardening models, so FE predictions may lose accuracy.[^R0277]

# Related concepts

- [isotropic hardening](/hardening_microstructure/isotropic-hardening.md)
- [kinematic hardening](/hardening_microstructure/kinematic-hardening.md)
- [strain path change](/hardening_microstructure/strain-path-change.md)
- [springback](/springback_residual/springback.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 1
