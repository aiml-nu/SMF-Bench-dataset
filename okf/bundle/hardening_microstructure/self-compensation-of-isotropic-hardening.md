---
type: Operation
title: self-compensation of isotropic hardening
description: A scalar term used to offset the contribution of other model components under monotonic loading, simplifying hardening model parameter identification.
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

A scalar term used to offset the contribution of other model components under monotonic loading, simplifying hardening model parameter identification.

# Key facts

- The self-compensation scalar term is used to cancel the contribution of other model components under monotonic loading.[^R0277]
- Self-compensation simplifies and clarifies the parameter identification procedure for the hardening model.[^R0277]
- The Armstrong-Frederick form of the self-compensation term is an explicit saturating function of the equivalent plastic strain, X* = C*/γ* (1 - exp(-γ* p)) with the scalar parameters defined in the source.[^R0277]

# Equations

- $X^{*} = \frac{C^{*}}{\gamma^{*}}\left(1-\exp(-\gamma^{*}\bar{p})\right)$ — Armstrong-Frederick self-compensation backstress as a function of equivalent plastic strain p-bar; C* and gamma* are model constants and p-bar is the equivalent plastic strain[^R0277]

# Related concepts

- [armstrong-frederick kinematic hardening](/hardening_microstructure/armstrong-frederick-kinematic-hardening.md)
- [equivalent plastic strain](/plasticity/equivalent-plastic-strain.md)
- [monotonic loading](/testing_characterisation/monotonic-loading.md)

[^R0277]: Parameter Identification and Modeling of Hardening to Preserve Identical Predictions under Monotonic Loading (2022), p. 5
