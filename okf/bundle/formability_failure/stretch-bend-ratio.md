---
type: Property
title: stretch bend ratio
description: Ratio of bending strain increment to membrane stretching strain increment, used to prescribe the deformation history in bend-stretch models.
tags: []
sources:
- id: R0127
  resource: /references/R0127.md
  title: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Ratio of bending strain increment to membrane stretching strain increment, used to prescribe the deformation history in bend-stretch models.

# Key facts

- A constant stretch-bend ratio is used to describe average monotonic tensile stretching of the cross-section, compared with an evolving ratio for non-monotonic compression-to-tension straining.[^R0127]
- Models with constant stretch-bend ratio 0.2 were used to compare boundary condition effects.[^R0127]

# Equations

- $\lambda = \frac{d\varepsilon_b}{d\varepsilon_{mem}}$ — Stretch-bend ratio; epsilon_b bending strain increment and epsilon_mem membrane stretching strain increment.[^R0127]

# Related concepts

- [superimposed bending](/formability_failure/superimposed-bending.md)
- [strain formulation](/formability_failure/strain-formulation.md)

[^R0127]: Novel Instability Framework to Predict Local Formability in 3rd Gen AHSS B-Pillar Technology Demonstrator (2022), p. 15, 17
