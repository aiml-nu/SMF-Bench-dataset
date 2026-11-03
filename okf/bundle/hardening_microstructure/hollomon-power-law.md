---
type: Model
title: hollomon power law
description: Power-law hardening model relating true stress to true strain with a strength coefficient K and strain hardening exponent n; on log-log axes it is a straight line of slope n.
tags: []
sources:
- id: R0151
  resource: /references/R0151.md
  title: Sheet Metal Forming (2.810 lecture 6)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Power-law hardening model relating true stress to true strain with a strength coefficient K and strain hardening exponent n; on log-log axes it is a straight line of slope n.

# Key facts

- True stress can be expressed as a power law of true strain with strength coefficient K and strain hardening exponent n.[^R0151]
- On a log-log plot of true stress versus true strain the Hollomon law is a straight line whose slope is n and whose intercept at zero log strain equals log K.[^R0151]

# Equations

- $\sigma_{tr}=K\varepsilon_{tr}^{n}$ — Hollomon power law: true stress sigma_tr, strength coefficient K, true strain epsilon_tr, strain hardening exponent n[^R0151]
- $\log(\sigma_{tr})=n\log(\varepsilon_{tr})+\log K$ — logarithmic form of the Hollomon law; slope n, intercept log K[^R0151]

# Related concepts

- [true stress and strain](/plasticity/true-stress-and-strain.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)
- [yield stress](/plasticity/yield-stress.md)

[^R0151]: Sheet Metal Forming (2.810 lecture 6) (2015), p. 22, 23, 24
