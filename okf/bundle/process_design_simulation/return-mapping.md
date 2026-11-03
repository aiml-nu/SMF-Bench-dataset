---
type: Operation
title: return mapping
description: Stress update algorithm that maps a trial stress back onto the yield surface; accuracy depends on strain increment size.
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

Stress update algorithm that maps a trial stress back onto the yield surface; accuracy depends on strain increment size.

# Key facts

- A plastic strain direction estimated at the start of a time step is accurate for small strain increments but gives unacceptable stress errors when the strain increment is more than an order of magnitude larger than the yield strain, because the return does not reach the yield surface.[^R0043]
- A maximum single strain increment of half the material yield strain gave good stress prediction for the tested loadings.[^R0043]
- A semi-implicit stress update in GYS was accurate with the time step calculated by LS-DYNA for stability.[^R0043]

# Related concepts

- [generalized yield surface](/plasticity/generalized-yield-surface.md)

[^R0043]: Development of a Generalized Yield Surface for Isotropic, Pressure-Insensitive Metal Plasticity With Differing Tension, Compression, and Shear Yield Strengths (2020), p. 102, 108, 109
