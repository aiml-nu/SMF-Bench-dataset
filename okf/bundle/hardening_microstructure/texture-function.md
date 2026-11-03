---
type: Model
title: texture function
description: Orientation density f(g) of crystallites, parameterised by generalised spherical harmonics for efficient computation.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Orientation density f(g) of crystallites, parameterised by generalised spherical harmonics for efficient computation.

# Key facts

- The texture function f(g) is expanded in generalised spherical harmonics with coefficients obtained from pole figures by pole figure inversion.[^R0407]
- Cubic metals need only the lowest non-random approximation with truncation Lmin = 4 for r-value prediction, while the process-to-texture relation needs L about 30.[^R0407]

# Equations

- $f(g)=\sum_{k=0}^{L}\sum_{l}\sum_{m} C_k^{lm}T_k^{lm}(g)$ — Series expansion of texture function; C are texture coefficients and T generalised spherical harmonics.[^R0407]

# Related concepts

- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)
- [taylor model](/plasticity/taylor-model.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 74, 75
