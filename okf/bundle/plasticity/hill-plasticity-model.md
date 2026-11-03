---
type: Model
title: hill plasticity model
description: Generalization of von Mises yield criterion to anisotropic sheet materials, used for rolled sheet.
tags: []
sources:
- id: R0147
  resource: /references/R0147.md
  title: Topology Optimization of a Stamping Die
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Generalization of von Mises yield criterion to anisotropic sheet materials, used for rolled sheet.

# Key facts

- Hill plasticity generalizes the von Mises criterion to anisotropic materials and is used to model the anisotropic behaviour of rolled sheet.[^R0147]
- For transverse anisotropy under plane stress, the Hill yield function uses the anisotropic hardening parameter R, with R = 1.78 for the blank steel.[^R0147]

# Equations

- $f=\left(\frac{1}{1+R}\right)^{1/2}\left(\sigma_{11}^2+\frac{R}{1}\sigma_{22}^2... \right)$ — Hill yield function for transversely anisotropic plane stress (simplified notation from source); sigma11 and sigma22 normal stresses, sigma12 in-plane shear, R anisotropy parameter.[^R0147]

# Related concepts

- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [anisotropy](/plasticity/anisotropy.md)

[^R0147]: Topology Optimization of a Stamping Die (2006), p. 16, 24, 44
