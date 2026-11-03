---
type: Model
title: plane stress yield criterion BBC 2008
description: Banabic-Balan-Comsa 2008 anisotropic plane stress yield criterion built from linear transformations of the stress tensor, with 8 or 16 coefficients, identified from uniaxial and biaxial tests.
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

Banabic-Balan-Comsa 2008 anisotropic plane stress yield criterion built from linear transformations of the stress tensor, with 8 or 16 coefficients, identified from uniaxial and biaxial tests.

# Key facts

- The BBC 2008 criterion exists in an 8-parameter version (s=1) and a 16-parameter version (s=2), where s is the summation limit.[^R0407]
- The 16-parameter BBC 2008 version predicts r-values noticeably better than the 8-parameter version and can reproduce the occurrence of 8 ears in cup deep drawing, whereas the 8-parameter version predicts at most 4 ears.[^R0407]
- BBC 2008 does not use linear transformations of the stress tensor in the same way as other formulations, which is expected to give superior computational efficiency in sheet forming simulation.[^R0407]

# Equations

- $\sigma_h = Y_h F_h,\quad y_h = Y_h/Y = 1/F_h$ — Equivalent stress for uniaxial traction at angle h from RD equals the predicted uniaxial yield stress times F_h; normalised uniaxial yield stress y_h is the reciprocal of F_h.[^R0407]
- $r_h = \frac{F_h}{G_h}-1$ — Lankford r-value at angle h from RD, where G_h comes from the plastic strain-rate components in the in-plane direction h+90 and the through-thickness direction.[^R0407]

# Related concepts

- [r-value](/plasticity/r-value.md)
- [yield locus](/plasticity/yield-locus.md)
- [anisotropy](/plasticity/anisotropy.md)
- [biaxial yield stress](/plasticity/biaxial-yield-stress.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 38, 39, 40, 41
