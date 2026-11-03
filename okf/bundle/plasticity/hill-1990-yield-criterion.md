---
type: Model
title: hill 1990 yield criterion
description: A non-quadratic anisotropic yield criterion by Hill (1990) with an exponent m and constants a and b; it predicts well but uses only the diagonal (45 degree) information, giving poorer planar anisotropy prediction.
tags: []
sources:
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A non-quadratic anisotropic yield criterion by Hill (1990) with an exponent m and constants a and b; it predicts well but uses only the diagonal (45 degree) information, giving poorer planar anisotropy prediction.

# Key facts

- The Hill 1990 criterion uses an exponent m determined from the yield stress ratios and r45, plus constants a and b derived from yield stresses at 0, 45, 90 degrees and equibiaxial yield stress.[^R0033]
- In the review, Hill 1990 gave the second-best global accuracy index and is better than Barlat 1989 in planar anisotropy predictions only when compared on yield-locus accuracy, because it uses only the function equivalent to the diagonal path.[^R0033]
- Hill 1990 forms a balance between user-friendliness and accuracy together with Barlat 1989.[^R0033]

# Equations

- $\left(\frac{2\sigma_b}{\sigma_{45}}\right)^m=2(1+r_{45})$ — Relation giving exponent m; sigma_b equibiaxial yield stress, sigma_45 yield stress at 45 degrees, r45 plastic strain ratio at 45 degrees[^R0033]
- $\left(\frac{\sigma_b}{\tau}\right)^m=1+2r_{45}$ — Ratio of equibiaxial yield stress to pure shear yield stress tau in terms of r45[^R0033]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [accuracy index](/testing_characterisation/accuracy-index.md)

[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 2, 4, 6
