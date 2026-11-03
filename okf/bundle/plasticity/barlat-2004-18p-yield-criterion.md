---
type: Model
title: Barlat 2004-18p yield criterion
description: Three-dimensional anisotropic yield criterion using two linear transformations of the stress deviator with 18 coefficients, able to predict six or eight ears in cup drawing.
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

Three-dimensional anisotropic yield criterion using two linear transformations of the stress deviator with 18 coefficients, able to predict six or eight ears in cup drawing.

# Key facts

- Each linear transformation in the Barlat 2004-18p criterion provides 9 coefficients, so the two transformations together give 18 coefficients.[^R0407]
- The model predicts the occurrence of six and eight ears in cup drawing, which is its main advantage.[^R0407]
- The model is not user-friendly and needs crystal plasticity models to evaluate some parameters, including out-of-plane shear data.[^R0407]

# Related concepts

- [earing](/quality_defects/earing.md)
- [yield locus](/plasticity/yield-locus.md)
- [crystal plasticity](/plasticity/crystal-plasticity.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 38, 39, 40
