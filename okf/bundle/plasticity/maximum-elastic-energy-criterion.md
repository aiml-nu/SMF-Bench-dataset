---
type: Model
title: maximum elastic energy criterion
description: Beltrami yield criterion stating yielding begins when the elastic strain energy density reaches the value at yield in a uniaxial tensile test.
tags: []
sources:
- id: R0038
  resource: /references/R0038.md
  title: Slides on Yield Criteria
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Beltrami yield criterion stating yielding begins when the elastic strain energy density reaches the value at yield in a uniaxial tensile test.

# Key facts

- Yielding is predicted when the elastic strain energy density w is below the critical value w_L, where w_L equals sigma_L squared divided by 2E, obtained from a tensile test.[^R0038]
- The elastic strain energy density is expressed in principal stresses lambda1, lambda2, lambda3 with Poisson's ratio v as w = (1/2E)(sum of squared principal stresses minus 2v times the sum of pairwise products).[^R0038]
- The Beltrami equivalent stress is the square root of the bracketed quadratic form of principal stresses and Poisson's ratio, and yielding is predicted when it is below the yield stress sigma_L.[^R0038]

# Equations

- $\sigma_{id}^{(B)}=\sqrt{\lambda_1^2+\lambda_2^2+\lambda_3^2-2\upsilon(\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_2\lambda_3)}$ — Beltrami equivalent stress from principal stresses lambda_i and Poisson's ratio upsilon; yielding when below sigma_L[^R0038]
- $w_L=\frac{1}{2E}\sigma_L^2$ — critical elastic strain energy density at yield in tensile test; E is Young's modulus, sigma_L yield stress[^R0038]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0038]: Slides on Yield Criteria (2018), p. 13
