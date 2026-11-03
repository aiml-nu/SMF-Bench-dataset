---
type: Model
title: Logan-Hosford yield criterion
description: A non-quadratic 2D yield criterion with exponent p and Lankford coefficient R, reducing to von Mises when R=1 and p=2.
tags: []
sources:
- id: R0320
  resource: /references/R0320.md
  title: Forming Limit Diagram (FLD) for sheet metal forming applications
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

A non-quadratic 2D yield criterion with exponent p and Lankford coefficient R, reducing to von Mises when R=1 and p=2.

# Key facts

- The order p of the Logan-Hosford yield surface is typically between 2 and 12; when R=1 and p=2 it reduces to the quadratic von Mises criterion.[^R0320]
- Yield surfaces with different p can look similar, yet the calculated strain-based FLD can differ significantly; increasing p shrinks the yield surface and reduces formability on the right branch.[^R0320]

# Equations

- $\sigma_{eq}=f(\sigma_1,\sigma_2)=\left[\frac{|\sigma_1|^p}{...}+\dots\right]^{1/p}$ — Non-quadratic 2D equivalent stress with exponent p and Lankford coefficient R, where sigma1 and sigma2 are major and minor principal true stresses (exact form as garbled in source).[^R0320]
- $\sigma_{eq}=\sqrt{\sigma_1^2+\sigma_2^2-\sigma_1\sigma_2}$ — Von Mises equivalent stress for plane stress; sigma1 and sigma2 are major and minor principal true stresses.[^R0320]

# Related concepts

- [lankford coefficient](/plasticity/lankford-coefficient.md)
- [von mises yield criterion](/plasticity/von-mises-yield-criterion.md)
- [yield surface](/plasticity/yield-surface.md)

[^R0320]: Forming Limit Diagram (FLD) for sheet metal forming applications (2021), p. 2, 8
