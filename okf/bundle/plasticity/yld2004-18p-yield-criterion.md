---
type: Model
title: yld2004-18p yield criterion
description: Yld2004-18p is a convex anisotropic yield criterion for 3D stress states using 18 parameters built from two linearly transformed deviatoric stresses.
tags:
- yield criterion
- anisotropy
- yld2004-18p
- convexity
- r-value
- sheet metal
sources:
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Yld2004-18p is an anisotropic yield criterion that extends yld2000-2d to three-dimensional stress states [^R0048]. It uses two linear transformations of the deviatoric stress, combined through absolute eigenvalue differences over nine pairs [^R0407]. The criterion is described as capable of representing normal and in-plane anisotropy of stress and R-values [^R0048]. It is convex, so it can serve as a yield or plastic potential function [^R0048].

# Key facts
### Parameters and scope
- Uses 18 anisotropy parameters, of which only 16 are independent [^R0048].
- Extends yld2000-2d from two-dimensional to three-dimensional stress states [^R0048].

### Convexity
- Proven convex by Barlat et al., so it remains convex when used as a yield or plastic potential function [^R0048].

### Accuracy
- Yield stress and R-value predictions were reported as more accurate than yld2000-2d for forming anisotropy, according to several prior studies cited by the authors [^R0048].

### Structure
- Combines two transformed stress tensors s' and s'' and sums absolute eigenvalue differences over all nine pairs, with a scaling of 4 on the right-hand side [^R0407].
- The exponent m follows the same interpretation as Yld91: m is 6 for BCC and 8 for FCC [^R0407].
- Exponent values in the paper's tables are a=8 for fcc and a=6 for bcc [^R0048]. This agrees with the m values for BCC and FCC given in [^R0407].

# Equations
- Equivalent stress: $\bar\sigma = f(\sigma) = \left(\frac{\sum_i \sum_j |\tilde s'_i - \tilde s''_j|^a}{2}\right)^{1/a}$, where $\tilde s'_i$ and $\tilde s''_j$ are the principal values of the two linearly transformed deviatoric stresses, $a$ is the exponent, and $\bar\sigma$ is the equivalent stress [^R0048][^R0048][^R0048].
- Yield function: $\phi(\sigma)=\sum_{i,j=1}^{3}|s'_i-s''_j|^m-4\sigma_0^m=0$, where $s'_i$ and $s''_j$ are eigenvalues of the two transformed deviatoric stresses, $m$ is the exponent, and $\sigma_0$ is the reference flow stress [^R0407].

# Practical guidance
- Use the exponent a=8 for fcc materials and a=6 for bcc materials, as tabulated in the source paper [^R0048].

# Related concepts

- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [yield function](/plasticity/yield-function.md)
- [r-value](/plasticity/r-value.md)
- [anisotropy](/plasticity/anisotropy.md)
- [hill48 yield criterion](/plasticity/hill48-yield-criterion.md)
- [yld91 yield criterion](/plasticity/yld91-yield-criterion.md)
- [gurson model](/formability_failure/gurson-model.md)

[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 2, 3, 5, 6, 15
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 169
