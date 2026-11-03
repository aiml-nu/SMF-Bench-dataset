---
type: Property
title: plate thickness
description: Sheet thickness and its ratio to curvature radius, which control the critical wrinkling stress and the non-dimensional deflection w0/h.
tags: []
sources:
- id: R0388
  resource: /references/R0388.md
  title: Analytical model for the prediction of wrinkling of rear pressure bulkheads
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Sheet thickness and its ratio to curvature radius, which control the critical wrinkling stress and the non-dimensional deflection w0/h.

# Key facts

- Wrinkling onset is expressed as a non-dimensional central deflection w0/h, with values near 4 for spherical punch loading and near 3 for vacuum loading.[^R0388]
- In the spherical punch analysis, Poisson's ratio of 0.3 makes wrinkling begin at higher displacement as Poisson's ratio increases.[^R0388]

# Equations

- $\delta=\frac{w}{h}, \quad \alpha=\frac{a^2}{Rh}$ — Non-dimensional deflection (w central deflection, h thickness) and shape parameter (a plate radius, R final curvature radius).[^R0388]

# Related concepts

- [wrinkling](/quality_defects/wrinkling.md)
- [energy method](/process_design_simulation/energy-method.md)
- [poisson's ratio](/plasticity/poisson-s-ratio.md)

[^R0388]: Analytical model for the prediction of wrinkling of rear pressure bulkheads (2014), p. 23, 30, 33, 43
