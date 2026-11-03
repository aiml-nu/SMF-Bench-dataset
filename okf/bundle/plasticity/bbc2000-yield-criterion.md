---
type: Model
title: bbc 2000 yield criterion
description: The BBC 2000 anisotropic plane-stress yield criterion, which extends Hill 1948 and Barlat 1989 using a linear transformation of the Cauchy stress.
tags:
- yield criterion
- anisotropy
- bbc2000
- plane stress
- barlat
- sheet metal
aliases:
- BBC2000 yield criterion
sources:
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
- id: R0041
  resource: /references/R0041.md
  title: Recent Anisotropic Yield Criteria for Sheet Metals
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Banabic-Balan-Comsa (BBC 2000) criterion is an anisotropic plane-stress yield criterion developed from Hill 1948 and Barlat 1989 [^R0033]. It introduces anisotropy through a linear transformation of the Cauchy stress tensor with material parameters a, b, c, k and coefficients d, e, f, g [^R0041]. It uses eight mechanical inputs and gives greater accuracy and flexibility than Hill 1948, at the expense of simplicity [^R0033].

# Key facts

### Origin and inputs
- Developed from Hill 1948 and Barlat 1989 [^R0033].
- Uses experimental data r0, r45, r90, rb, sigma0, sigma90, sigma45 and sigma_b [^R0033].
- The review described it as having the highest accuracy among the criteria compared, at the cost of simplicity [^R0033].

### Accuracy
- For AA3103 aluminium it had the lowest comprehensive accuracy index (17.65 percent) among the four criteria compared [^R0033].
- The review concludes it gives far greater accuracy and flexibility than Hill 1948 but is less simple and less user-friendly [^R0033].

### Formulation
- Anisotropy is introduced by a fourth-order linear transformation tensor L applied to the Cauchy stress [^R0041].
- L must be symmetric, invariant to the material symmetry group, and make the transformed stress traceless [^R0041].
- Convexity of the yield surface is ensured when a lies in [0,1] and k is a strictly positive integer [^R0041].

### Parameter identification
- The exponent k is set by crystal structure: k = 3 for BCC alloys and k = 4 for FCC alloys [^R0041].
- The other seven parameters are identified by minimising an error function with the Nelder-Mead downhill simplex method [^R0041].

# Equations
- Equivalent stress as printed in the source, where a and k are material factors and Gamma and Psi are linear functions of stresses with coefficients M, N, P, Q: $\bar\sigma=\left[a(\Gamma+\Psi)^{2k}+a(\Gamma-\Psi)^{2k}+(1-a)(2\Psi)^{2k}\right]^{1/2k}$ [^R0033].
- Simplified form in terms of transformed-stress functions Gamma and Psi, with exponent k and material constant c: $\bar{\sigma}=\left[\left|\Gamma+\Psi\right|^{k}+\left|\Gamma-\Psi\right|^{k}+c\left|\Psi\right|^{k}\right]^{1/k}$ [^R0041].

# Practical guidance
- Choose k = 3 for BCC alloys and k = 4 for FCC alloys [^R0041].
- Identify the remaining parameters by least-squares-type error minimisation with the Nelder-Mead simplex method [^R0041].

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [barlat 1989 yield criterion](/plasticity/barlat-1989-yield-criterion.md)
- [hill 1948 yield criterion](/plasticity/hill-1948-yield-criterion.md)
- [accuracy index](/testing_characterisation/accuracy-index.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [r-value](/plasticity/r-value.md)

[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 3, 5, 6
[^R0041]: Recent Anisotropic Yield Criteria for Sheet Metals (2002), p. 2, 3
