---
type: Model
title: hill criterion
description: Anisotropic quadratic yield criterion for orthotropic materials such as rolled sheets, extending von Mises with six coefficients.
tags: []
sources:
- id: R0100
  resource: /references/R0100.md
  title: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Anisotropic quadratic yield criterion for orthotropic materials such as rolled sheets, extending von Mises with six coefficients.

# Key facts

- Hill's 1948 criterion extends von Mises to orthotropic materials, with coefficients F, G, H, L, M, N describing anisotropy.[^R0100]
- If F=G=H=1 and L=M=N=3 the Hill criterion reduces to the isotropic von Mises criterion.[^R0100]
- Because the criterion is quadratic, changing the sign of all stresses does not change the yield condition, so it cannot capture tension-compression asymmetry such as the Bauschinger effect.[^R0100]
- The generalized Hill criterion of 1979 is non-quadratic but applies only when principal stress directions align with the orthotropic axes.[^R0100]

# Equations

- $F(\sigma_{yy}-\sigma_{zz})^2+G(\sigma_{zz}-\sigma_{xx})^2+H(\sigma_{xx}-\sigma_{yy})^2+2L\tau_{yz}^2+2M\tau_{zx}^2+2N\tau_{xy}^2=1$ — Hill quadratic yield function with anisotropy coefficients F to N.[^R0100]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [anisotropic yield criterion](/plasticity/anisotropic-yield-criterion.md)

[^R0100]: Yield Surface Identification of Functional Materials and Its Evolution Reflecting Deformation History under Complex Loadings (2025), p. 102, 103
