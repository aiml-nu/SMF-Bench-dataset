---
type: Model
title: adaptive integration
description: Integration strategy that locates stress discontinuities, subdivides the thickness interval and places integration points accordingly.
tags: []
sources:
- id: R0085
  resource: /references/R0085.md
  title: 'Numerical Product Design: Springback Prediction, Compensation and Optimization'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Integration strategy that locates stress discontinuities, subdivides the thickness interval and places integration points accordingly.

# Key facts

- The interval manager locates discontinuities in the stress profile, defines subintervals and adapts integration points; the interval processor applies the integration rule.[^R0085]
- Relocated or new integration points lack history, so internal variables must be interpolated from old points.[^R0085]

# Related concepts

- [through-thickness integration](/process_design_simulation/through-thickness-integration.md)

[^R0085]: Numerical Product Design: Springback Prediction, Compensation and Optimization (2008), p. 4, 5
