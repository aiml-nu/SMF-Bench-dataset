---
type: Operation
title: error function minimization
description: Fitting technique that determines unknown material parameters by minimizing a weighted sum of squared differences between experimental and calculated stresses and r-values.
tags: []
sources:
- id: R0385
  resource: /references/R0385.md
  title: Analysis of Side-Wall Wrinkling in Deep Drawing Processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Fitting technique that determines unknown material parameters by minimizing a weighted sum of squared differences between experimental and calculated stresses and r-values.

# Key facts

- The error function is a weighted sum of squared relative differences between experimental and yield-function-calculated normalized yield stresses, biaxial flow stress and r-values.[^R0385]

# Equations

- $F=\sum_{i=1}^{n} w_i\left(\frac{\sigma_{i}^{exp}-\sigma_{i}^{th}}{\sigma_{i}^{exp}}\right)^2+w_b\left(\frac{\sigma_{b}^{exp}-\sigma_{b}^{th}}{\sigma_{b}^{exp}}\right)^2+\sum_{j=1}^{m} w_j\left(\frac{r_{j}^{exp}-r_{j}^{th}}{r_{j}^{exp}}\right)^2$ — Error function F to minimize; w are weight factors, sigma are normalized yield stresses at n loading angles, sigma_b is biaxial flow stress, r_j are r-values at m angles; superscript exp is experimental and th is calculated from the yield function.[^R0385]

# Related concepts

- [anisotropy coefficient](/plasticity/anisotropy-coefficient.md)
- [yield criterion](/plasticity/yield-criterion.md)
- [r-value](/plasticity/r-value.md)

[^R0385]: Analysis of Side-Wall Wrinkling in Deep Drawing Processes (2022), p. 3
