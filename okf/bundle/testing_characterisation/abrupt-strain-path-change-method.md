---
type: Test Method
title: abrupt strain-path change method
description: Method to determine the subsequent yield surface by applying an abrupt change of strain path right after pre-strain, without elastic unloading, and tracing the loading point in stress space.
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

Method to determine the subsequent yield surface by applying an abrupt change of strain path right after pre-strain, without elastic unloading, and tracing the loading point in stress space.

# Key facts

- The method avoids the laborious classical approach of pre-straining many identical samples, elastically unloading them and reloading each under different paths until yield.[^R0096]
- If the plastic strain accumulated during the transient after the path change is small, the loading point traces a part of the subsequent yield surface in stress space.[^R0096]
- The method produces a vertex at the start of the second strain path, which the unloading-reloading method does not show.[^R0096]
- In simulations, a biaxial pre-strain to nominal strain 0.01 was followed by an abrupt switch to shear; the trace of the loading point in stress space was recorded.[^R0096]

# Related concepts

- [yield surface](/plasticity/yield-surface.md)
- [vertex effect](/plasticity/vertex-effect.md)
- [apparent non-normality](/plasticity/apparent-non-normality.md)

[^R0096]: Prediction of the yield surface evolution and some apparent non-normality effects after abrupt strain-path change using classical plasticity (2019), p. 2, 8
