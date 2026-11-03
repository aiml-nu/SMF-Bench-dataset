---
type: Model
title: Barlat 2000-2d yield criterion
description: Plane-stress anisotropic criterion for aluminium sheet that uses two linear transformations applied to two isotropic yield functions, giving up to eight coefficients.
tags: []
sources:
- id: R0041
  resource: /references/R0041.md
  title: Recent Anisotropic Yield Criteria for Sheet Metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Plane-stress anisotropic criterion for aluminium sheet that uses two linear transformations applied to two isotropic yield functions, giving up to eight coefficients.

# Key facts

- A single linear transformation of the deviatoric stress gives only one free coefficient (C66) for plane stress to account for the 45-degree yield stress and r-value, so two transformations of two isotropic functions are used to obtain more coefficients.[^R0041]
- The Barlat 2000-2d model uses eight coefficients alpha1 to alpha8; the first six are fitted to uniaxial yields at 0 and 90 degrees, the balanced biaxial yield and r-value, and alpha7 and alpha8 are fitted to the 45-degree yield stress and r-value.[^R0041]

# Equations

- $\Phi=\Phi'+\Phi''=\left|\tilde{X}'_1-\tilde{X}'_2\right|^{a}+\left|2\tilde{X}''_2+\tilde{X}''_1\right|^{a}+\left|2\tilde{X}''_1+\tilde{X}''_2\right|^{a}=2\bar{\sigma}^{a}$ — Barlat 2000 plane-stress yield function: sum of two isotropic functions of transformed principal stresses, equated to 2 times effective stress to the power a, where a is an exponent (material coefficient).[^R0041]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [aluminium alloy](/economics_sustainability/aluminium-alloy.md)

[^R0041]: Recent Anisotropic Yield Criteria for Sheet Metals (2002), p. 3, 4, 7
