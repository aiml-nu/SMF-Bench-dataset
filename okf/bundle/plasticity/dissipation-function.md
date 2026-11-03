---
type: Model
title: dissipation function
description: Legendre conjugate of the indicator function of the yield convex; used to derive macroscopic yield criteria of porous materials from microscopic dissipation.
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

Legendre conjugate of the indicator function of the yield convex; used to derive macroscopic yield criteria of porous materials from microscopic dissipation.

# Key facts

- For a yield surface of the form sum |x_i|^p = sigma_0^p, the dissipation function is sum |y_i|^q to the power 1/q with 1/p+1/q=1.[^R0407]
- For a symmetric matrix function defined by a symmetric convex function of its eigenvalues, the Legendre dual is obtained by applying the dual to the eigenvalues only.[^R0407]

# Equations

- $w(y)=r_0(|y_1|^q+\dots+|y_n|^q)^{1/q},\quad \frac{1}{p}+\frac{1}{q}=1$ — Dissipation function for p-norm type yield surface; r_0 scaling stress, y_i dual variables[^R0407]

# Related concepts

- [gurson model](/formability_failure/gurson-model.md)
- [yld91 yield criterion](/plasticity/yld91-yield-criterion.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 170
