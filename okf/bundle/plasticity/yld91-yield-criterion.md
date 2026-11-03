---
type: Model
title: yld91 yield criterion
description: Non-quadratic anisotropic yield criterion for aluminium sheet based on linear transformations of the deviatoric stress; exponent m is 6 for BCC and 8 for FCC metals.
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

Non-quadratic anisotropic yield criterion for aluminium sheet based on linear transformations of the deviatoric stress; exponent m is 6 for BCC and 8 for FCC metals.

# Key facts

- Yld91 uses linearly transformed deviatoric stresses with fourth-order anisotropy tensors C' and C'' and is pressure independent.[^R0407]
- Choosing m=2 with a symmetric C' gives the Hill48 quadratic criterion; all coefficients equal to 1 gives the von Mises criterion.[^R0407]
- Exponent m is 6 for BCC metals and 8 for FCC metals.[^R0407]

# Equations

- $\phi(\sigma)=|s'_1-s'_2|^m+|s'_2-s'_3|^m+|s'_3-s'_1|^m-2\sigma_0^m=0$ — Yld91 yield function; s'_i eigenvalues of transformed deviatoric stress, sigma_0 scaling stress, m exponent[^R0407]

# Related concepts

- [gurson model](/formability_failure/gurson-model.md)
- [hill yield criterion](/plasticity/hill-yield-criterion.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 168, 169
