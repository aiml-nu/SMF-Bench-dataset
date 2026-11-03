---
type: Model
title: convex cutting-plane algorithm
description: Semi-implicit elastic-predictor plastic-corrector stress integration scheme with Newton-Raphson iteration, used to implement the non-associated model in a UMAT.
tags: []
sources:
- id: R0048
  resource: /references/R0048.md
  title: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Semi-implicit elastic-predictor plastic-corrector stress integration scheme with Newton-Raphson iteration, used to implement the non-associated model in a UMAT.

# Key facts

- The algorithm first computes an elastic trial stress and, if F > 0, returns the stress to the yield surface with Newton-Raphson iteration on the plastic multiplier.[^R0048]
- A semi-implicit algorithm tends to overestimate R-values, so the step increment was limited to 0.001 with total time 1.0 in this study.[^R0048]

# Equations

- $\sigma_{trial}=\sigma^{(n)}+D_e:d\varepsilon$ — Elastic trial stress from previous stress plus elastic stiffness times strain increment.[^R0048]
- $\delta\lambda=\frac{F}{\partial f/\partial\sigma:D_e:\partial g/\partial\sigma+\partial\sigma_{flow}/\partial\varepsilon^p\, g/f}$ — Newton-Raphson increment of plastic multiplier; F is yield residual, D_e elastic stiffness.[^R0048]

# Related concepts

- [non-associated flow rule](/plasticity/non-associated-flow-rule.md)
- [r-value](/plasticity/r-value.md)
- [hardening law](/hardening_microstructure/hardening-law.md)

[^R0048]: A non-associated constitutive model based on yld2004-18p yield criterion and its applications on sheet metal forming analysis (2025), p. 7, 16, 17
