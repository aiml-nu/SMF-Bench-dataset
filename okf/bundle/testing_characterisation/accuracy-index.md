---
type: Property
title: accuracy index
description: A composite percentage index beta = phi + delta + gamma that measures how well a yield criterion predicts the yield locus, planar yield stress and planar r-value against experiments.
tags: []
sources:
- id: R0033
  resource: /references/R0033.md
  title: 'Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A composite percentage index beta = phi + delta + gamma that measures how well a yield criterion predicts the yield locus, planar yield stress and planar r-value against experiments.

# Key facts

- The global accuracy index beta is the sum of the yield-locus index phi, the planar yield stress index delta and the planar anisotropy coefficient index gamma, each in percent; lower values indicate better prediction.[^R0033]
- For AA3103 the comprehensive index beta was 54.29% for Hill 1948, 56.03% for Hill 1990, 42.56% for Barlat 1989 and 17.65% for BBC 2000.[^R0033]

# Equations

- $\phi=\frac{\sqrt{\sum_{i=1}^{n} d^2(P_i,Q_i)}}{Y}\times100\%$ — Yield locus error; d is distance between predicted and experimental points, Y reference yield stress[^R0033]
- $\delta=\sqrt{\sum_{i=1}^{n}\left(\frac{\sigma^e_{\theta i}-\sigma^t_{\theta i}}{\sigma^e_{\theta i}}\right)}\times100\%$ — Planar uniaxial yield stress error; sigma^e experimental, sigma^t predicted, at angle theta_i[^R0033]
- $\gamma=\sqrt{\sum_{i=1}^{n}\left(\frac{r^e_{\theta i}-r^t_{\theta i}}{r^e_{\theta i}}\right)}\times100\%$ — Planar anisotropy coefficient error; r^e experimental, r^t predicted r-values at angle theta_i[^R0033]
- $\beta=\phi+\delta+\gamma\ [\%]$ — Comprehensive accuracy index[^R0033]

# Related concepts

- [yield criterion](/plasticity/yield-criterion.md)
- [yield locus](/plasticity/yield-locus.md)
- [anisotropy coefficient](/plasticity/anisotropy-coefficient.md)

[^R0033]: Frequently used Anisotropic Yield Criteria for Sheet Metal Applications: A Review (2016), p. 4, 5
