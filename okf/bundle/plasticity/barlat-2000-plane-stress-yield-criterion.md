---
type: Model
title: Barlat 2000 plane stress yield criterion
description: Plane stress yield function built from two linear transformations of the deviatoric stress applied to two isotropic functions, giving 8 independent anisotropy coefficients.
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

Plane stress yield function built from two linear transformations of the deviatoric stress applied to two isotropic functions, giving 8 independent anisotropy coefficients.

# Key facts

- For plane stress, the first-generation Barlat linear transformation model has 7 independent coefficients, but only one coefficient controls the 45 degree r-value.[^R0407]
- Using two linear transformations gives 8 independent anisotropy coefficients; identification needs 8 characteristics, and the biaxial anisotropy coefficient r_b is used as the eighth.[^R0407]

# Equations

- $U = U' + U'' = 2\sigma^a$ — Yield function as sum of two isotropic functions of transformed principal deviatoric stresses; a is the exponent set by crystal structure and sigma is the effective stress.[^R0407]

# Related concepts

- [r-value](/plasticity/r-value.md)
- [anisotropy](/plasticity/anisotropy.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 35, 36, 37
