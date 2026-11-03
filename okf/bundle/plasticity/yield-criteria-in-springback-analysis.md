---
type: Model
title: yield criteria in springback analysis
description: Tresca (maximum shear stress) and von Mises criteria used to relate the yield stress to the principal stresses in the bent sheet.
tags: []
sources:
- id: R0399
  resource: /references/R0399.md
  title: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Tresca (maximum shear stress) and von Mises criteria used to relate the yield stress to the principal stresses in the bent sheet.

# Key facts

- The Tresca criterion gives sigma_o = sigma_x(1 - nu) for plane strain bending with sigma_z = nu sigma_x in the bent sheet.[^R0399]
- The von Mises criterion gives sigma_o = sigma_x sqrt(1 - nu + nu^2) for the same stress state.[^R0399]
- The two criteria give nearly identical springback ratios after neglecting a very small last term, which is why the difference is negligible for Ro/t below about 20.[^R0399]

# Equations

- $\sigma_o=\sigma_x(1-\nu)\ \text{(Tresca)},\qquad \sigma_o=\sigma_x\sqrt{1-\nu+\nu^2}\ \text{(von Mises)}$ — Yield stress sigma_o in terms of the circumferential stress sigma_x for each criterion; nu Poisson's ratio.[^R0399]

# Related concepts

- [springback ratio](/springback_residual/springback-ratio.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)
- [modified ludwik stress-strain relation](/hardening_microstructure/modified-ludwik-stress-strain-relation.md)

[^R0399]: Springback Analysis in Sheet Metal Forming Using Modified Ludwik Stress-Strain Relation (2013), p. 3, 5, 9, 10
