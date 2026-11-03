---
type: Model
title: stretch-bending model
description: Analytical bar model of stretch-bending forming with an elasto-plastic material law and uniform stress profile along the bar, used to study springback and compensation.
tags: []
sources:
- id: R0083
  resource: /references/R0083.md
  title: 'Springback Compensation: Fundamental Topics and Practical Application'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Analytical bar model of stretch-bending forming with an elasto-plastic material law and uniform stress profile along the bar, used to study springback and compensation.

# Key facts

- The analytical bar model assumes an elasto-plastic material and a stress profile constant along the entire bar, and considers only springback caused by the internal moment after forming.[^R0083]
- The model is a gross simplification because compensation is applied only via the displacement at the bar end, whereas real tools are compensated over their whole surface.[^R0083]

# Equations

- $M=\int_{-t/2}^{t/2} \sigma(z)\, w\, z\, dz$ — Internal bending moment M from the stress distribution sigma(z) over the bar width w and thickness coordinate z (approximate form of the source equation).[^R0083]
- $\frac{1}{r}=\frac{1}{R}-\frac{M(R,\varepsilon_T)\,12}{E\,w\,t^3}$ — Radius r after elastic springback from forming radius R, moment M, Young's modulus E, width w and thickness t.[^R0083]

# Related concepts

- [springback](/springback_residual/springback.md)
- [compensation factor](/springback_residual/compensation-factor.md)
- [tension force](/springback_residual/tension-force.md)

[^R0083]: Springback Compensation: Fundamental Topics and Practical Application (2006), p. 2, 3
