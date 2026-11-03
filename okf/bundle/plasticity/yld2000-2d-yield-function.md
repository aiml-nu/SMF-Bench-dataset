---
type: Model
title: Yld2000-2d yield function
description: A non-quadratic plane-stress anisotropic yield function built from two linearly transformed deviatoric stresses with eight anisotropy coefficients and an exponent m.
tags: []
sources:
- id: R0046
  resource: /references/R0046.md
  title: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A non-quadratic plane-stress anisotropic yield function built from two linearly transformed deviatoric stresses with eight anisotropy coefficients and an exponent m.

# Key facts

- Yld2000-2d uses eight independent anisotropy coefficients and an exponent m; for isotropic behaviour all coefficients equal 1.0.[^R0046]
- For the Q&P 980 steel, an exponent of m=6 was used for both the plastic potential and the yield function calibrations.[^R0046]
- For the niobium sheet the independent coefficients were reduced from eight to six by setting alpha3=alpha5 and alpha4=alpha6 to fit the limited data.[^R0046]

# Equations

- $f = \frac{\phi' + \phi''}{2} = \sigma_y^m$ — Yield criterion: phi' and phi'' are functions of the principal values of the linearly transformed deviatoric stresses, sigma_y is the effective yield stress, m is the exponent[^R0046]

# Related concepts

- [anisotropy](/plasticity/anisotropy.md)
- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [plastic potential](/plasticity/plastic-potential.md)

[^R0046]: An Evolutionary Yield Function Model Based on Plastic Work and Non-Associated Flow Rule (2019), p. 2, 10, 11, 12, 13
