---
type: Model
title: Kuhn-Tucker conditions
description: Complementarity conditions for elastic-plastic loading that determine the plastic multiplier rate in the constitutive update.
tags: []
sources:
- id: R0043
  resource: /references/R0043.md
  title: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Complementarity conditions for elastic-plastic loading that determine the plastic multiplier rate in the constitutive update.

# Key facts

- The plastic multiplier rate is non-negative, the stress lies on or within the yield surface, and the stress stays on the surface during plastic loading.[^R0043]
- During continuous plastic loading the consistency condition f-dot equals zero enables the determination of the plastic multiplier rate.[^R0043]

# Equations

- $\dot{f}=0$ — Consistency condition: the yield function rate is zero during plastic loading.[^R0043]

# Related concepts

- [return mapping algorithm](/process_design_simulation/return-mapping-algorithm.md)
- [yield surface](/plasticity/yield-surface.md)
- [plastic multiplier](/plasticity/plastic-multiplier.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 91
