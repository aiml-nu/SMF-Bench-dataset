---
type: Model
title: hill quadratic yield criterion
description: Quadratic anisotropic yield function for sheet metals with material constants F, G, H, L, M, N describing directional strength of the matrix.
tags: []
sources:
- id: R0039
  resource: /references/R0039.md
  title: Approximate yield criteria for anisotropic metals with prolate or oblate voids
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Quadratic anisotropic yield function for sheet metals with material constants F, G, H, L, M, N describing directional strength of the matrix.

# Key facts

- The anisotropic matrix in the study obeys Hill's quadratic criterion, written with material constants F, G, H, L, M, N and the matrix yield stress sigma0.[^R0039]
- The isotropic von Mises criterion is recovered from the anisotropic tensor formulation when M equals the identity minus the hydrostatic projector, and the matrix plastic incompressibility condition holds.[^R0039]

# Equations

- $F(\sigma_{11}-\sigma_{22})^2 + G(\sigma_{22}-\sigma_{33})^2 + H(\sigma_{33}-\sigma_{11})^2 + 2L\sigma_{23}^2 + 2M\sigma_{13}^2 + 2N\sigma_{12}^2 - \frac{2}{3}\sigma_0^2 \le 0$ — Hill yield condition; F,G,H,L,M,N are anisotropy constants and sigma0 the matrix yield stress.[^R0039]

# Related concepts

- [plastic anisotropy](/plasticity/plastic-anisotropy.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [gurson model](/formability_failure/gurson-model.md)

[^R0039]: Approximate yield criteria for anisotropic metals with prolate or oblate voids (2006), p. 4
