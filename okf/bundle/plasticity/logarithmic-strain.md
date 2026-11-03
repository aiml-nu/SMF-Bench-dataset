---
type: Property
title: logarithmic strain
description: True (Hencky) strain measure computed from the ratio of current to initial side length; used to evaluate equivalent strain in RVE homogenisation.
tags: []
sources:
- id: R0017
  resource: /references/R0017.md
  title: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

True (Hencky) strain measure computed from the ratio of current to initial side length; used to evaluate equivalent strain in RVE homogenisation.

# Key facts

- Logarithmic strain components are computed as the natural logarithm of the current-to-initial length ratio, with a factor of 2 on the axial components in the script.[^R0017]

# Equations

- $E_{11}=2\ln(L_1),\; E_{22}=\ln(L_2),\; E_{33}=2\ln(L_3)$ — Logarithmic strain components along x, y, z; L_i is current side length in direction i with initial length 1. The factors follow the script as written.[^R0017]
- $\varepsilon_{eq}=\frac{2}{3}\sqrt{\frac{(E_{11}-E_{22})^2+(E_{22}-E_{33})^2+(E_{33}-E_{11})^2}{2}}$ — Equivalent von Mises strain from the logarithmic strain components.[^R0017]

# Related concepts

- [von mises equivalent stress](/plasticity/von-mises-equivalent-stress.md)
- [representative volume element](/process_design_simulation/representative-volume-element.md)

[^R0017]: Microstructural Modelling of Dual-Phase Steels through Polycrystalline Plasticity at RVE Level (2019), p. 98
