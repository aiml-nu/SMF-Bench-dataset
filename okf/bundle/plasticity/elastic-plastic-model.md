---
type: Model
title: elastic-plastic model
description: One-dimensional necking model with second-gradient energy extended to include loading and elastic unloading, solved incrementally.
tags: []
sources:
- id: R0336
  resource: /references/R0336.md
  title: Analysis of necking based on a one-dimensional model
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

One-dimensional necking model with second-gradient energy extended to include loading and elastic unloading, solved incrementally.

# Key facts

- A metal's unloading is modelled by adding a quadratic energy term active only during unloading, with stiffness E divided by the square of the stretch at onset of unloading, so the model captures both loading and unloading.[^R0336]
- Incremental solution tracks the boundary between loading and unloading regions, which moves from the block end toward the neck centre; the unloading region spreads rapidly after bifurcation.[^R0336]

# Equations

- $w_u(\lambda)=w(\lambda_u)+n_u(\lambda-\lambda_u)+\frac{E}{2\lambda_u^2}(\lambda-\lambda_u)^2$ — Unloading strain energy density; lambda is stretch, lambda_u the maximum stretch reached at the material point, n_u nominal stress at lambda_u, E Young's modulus.[^R0336]

# Related concepts

- [elastic unloading](/springback_residual/elastic-unloading.md)
- [necking](/formability_failure/necking.md)

[^R0336]: Analysis of necking based on a one-dimensional model (2016), p. 20, 21
