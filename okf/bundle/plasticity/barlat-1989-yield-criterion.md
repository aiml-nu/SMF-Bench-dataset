---
type: Model
title: barlat 1989 yield criterion
description: Barlat 1989 is a non-quadratic plane-stress yield criterion for planar anisotropic thin sheets, generalising Hosford's isotropic form with exponent m and parameters a, h, p.
tags:
- yield criterion
- anisotropy
- plane stress
- barlat
- sheet metal
- hosford
sources:
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The Barlat 1989 criterion is a non-quadratic yield criterion for thin sheets under plane stress with planar anisotropy. It generalises Hosford's isotropic criterion by introducing material constants a, h and p together with an exponent m. It is presented as balancing accuracy and simplicity [^R0033][^R0407].

# Key facts

### Parameters and exponent
- Material constants are a in [0,1], h (the ratio of yield stresses sigma_e/sigma90) and p, plus an exponent m [^R0033].
- Exponent m is recommended as 6 for BCC alloys and 8 for FCC alloys [^R0033].
- The exponent is described as an integer exponent M [^R0407].

### Performance
- The criterion has a slightly better overall quality index than Hill 1990 in the review [^R0033].
- It uses only uniaxial stresses in all three rolling directions, which gives poor agreement with biaxial experimental yield loci in the review [^R0033].

### Derivation
- Its uniaxial yield stress and r-value formulas follow from the same stress invariants evaluated along directions at angle theta [^R0407].

# Equations
- Equivalent stress: $\bar\sigma=\left[a|\hat K_1+\hat K_2|^m+a|\hat K_1-\hat K_2|^m+(1-a)|2\hat K_2|^m\right]^{1/m}$, where $\bar\sigma$ is the equivalent stress, $\hat K_1$ and $\hat K_2$ are linear combinations of transformed stresses, $a$ is a material constant and $m$ is the exponent [^R0033].
- Yield function: $f = a|k_1+k_2|^M + a|k_1-k_2|^M + (1-a)|2k_2|^M = \sigma_r^M$, where $k_1$, $k_2$ are stress invariants, $a$, $h$, $p$ are material parameters, $M$ is an integer exponent and $\sigma_r$ is the reference yield stress [^R0407].

Note: the two sources write the stress-invariant terms differently ($\hat K_1$, $\hat K_2$ versus $k_1$, $k_2$); both are retained as given.

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [accuracy index](/testing_characterisation/accuracy-index.md)

[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 3, 4, 6
[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 7, 8
