---
type: Model
title: hill-type yield criterion
description: Quadratic anisotropic yield function with six parameters F, G, H, L, M, N used to describe initial anisotropy from rolling texture.
tags: []
sources:
- id: R0095
  resource: /references/R0095.md
  title: On the distortion of yield surface under complex loading paths in sheet metal forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Quadratic anisotropic yield function with six parameters F, G, H, L, M, N used to describe initial anisotropy from rolling texture.

# Key facts

- The quadratic Hill-type equivalent stress uses an anisotropic operator with six parameters F, G, H, L, M and N.[^R0095]
- Initial anisotropy in sheet is assumed to come from texture induced during rolling.[^R0095]

# Equations

- $\sigma_{H} = \sqrt{(S^{d}-X):H:(S^{d}-X)}$ — Hill-type equivalent stress where S^d is the distorted deviatoric stress, X the back stress and H the anisotropic operator.[^R0095]

# Related concepts

- [yield surface distortion](/plasticity/yield-surface-distortion.md)
- [anisotropy](/plasticity/anisotropy.md)

[^R0095]: On the distortion of yield surface under complex loading paths in sheet metal forming (2014), p. 1, 2, 3
