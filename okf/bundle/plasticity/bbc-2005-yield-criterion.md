---
type: Model
title: BBC 2005 yield criterion
description: Plane-stress orthotropic yield criterion with nine material parameters (exponent k plus eight coefficients) identified from eight experimental values, reducing to Hill 1948 or Barlat 1989 in special cases.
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

Plane-stress orthotropic yield criterion with nine material parameters (exponent k plus eight coefficients) identified from eight experimental values, reducing to Hill 1948 or Barlat 1989 in special cases.

# Key facts

- The exponent k is fixed by crystal structure: k = 3 for BCC and k = 4 for FCC materials; convexity requires k ≥ 1 and a, b > 0.[^R0407]
- The eight parameters a, b, L, M, N, P, Q, R are identified from uniaxial yield stresses and r-values at 0, 45, 90 degrees plus biaxial yield stress and biaxial r-value, solved by Newton's method.[^R0407]
- Positive values of L, M, N, P, Q, R gave better predictions in numerical tests.[^R0407]
- Yield parameter Y may be any yield stress, such as uniaxial yield stress at a chosen angle or biaxial yield stress.[^R0407]

# Equations

- $\bar\sigma = [a|K+C|^{2k}+a|K-C|^{2k}+b|K+W|^{2k}+b|K-W|^{2k}]^{1/(2k)}$ — BBC 2005 equivalent stress; a,b material parameters, k integer exponent; C,K,W linear/quadratic combinations of plane stress components.[^R0407]
- $\bar\sigma(\sigma_{ab}) = Y$ — Yield surface: equivalent stress equals yield parameter Y.[^R0407]

# Related concepts

- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)
- [barlat 1989 yield criterion](/plasticity/barlat-1989-yield-criterion.md)
- [BBC2008 yield criterion](/plasticity/bbc2008-yield-criterion.md)
- [crystallographic texture](/hardening_microstructure/crystallographic-texture.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 9, 10, 11, 12, 20, 22
