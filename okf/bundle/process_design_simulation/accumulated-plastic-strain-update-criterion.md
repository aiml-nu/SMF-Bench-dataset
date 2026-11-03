---
type: Practice
title: accumulated plastic strain update criterion
description: Rule for updating the anisotropy model at an integration point only after accumulated plastic strain exceeds a critical value, to avoid costly per-increment recalibration.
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

Rule for updating the anisotropy model at an integration point only after accumulated plastic strain exceeds a critical value, to avoid costly per-increment recalibration.

# Key facts

- The yield criterion parameters are updated at an integration point only when the norm of the accumulated plastic strain since the last update reaches a critical value Pcr.[^R0407]
- Updating the anisotropy model at every time increment of an explicit FE analysis would be highly inefficient, so updates are postponed until the criterion is met.[^R0407]

# Equations

- $\mathbf{P}=\int_{t_{i-1}}^{t_i}\mathbf{D}(t)\,dt,\quad \|\mathbf{P}\|\geq P_{cr}$ — Accumulated plastic strain P integrates the plastic strain rate D between the previous update time t_{i-1} and current time t_i; update triggered when its norm reaches the critical value P_cr.[^R0407]

# Related concepts

- [yield locus](/plasticity/yield-locus.md)
- [BBC2008 yield criterion](/plasticity/bbc2008-yield-criterion.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 111
