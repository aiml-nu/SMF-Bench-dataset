---
type: Equation
title: true stress and true strain
description: Conversion of engineering stress and strain to true values for plastic deformation analysis, valid up to the onset of necking.
tags: []
sources:
- id: R0212
  resource: /references/R0212.md
  title: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Conversion of engineering stress and strain to true values for plastic deformation analysis, valid up to the onset of necking.

# Key facts

- True strain is the natural log of one plus engineering strain, and true stress is engineering stress multiplied by one plus engineering strain; these conversions are used up to the ultimate stress point.[^R0212]

# Equations

- $\varepsilon_t = \ln(\varepsilon + 1)$ — True strain from engineering strain epsilon.[^R0212]
- $\sigma_t = \sigma (\varepsilon + 1)$ — True stress from engineering stress sigma and engineering strain epsilon.[^R0212]

# Related concepts

- [hollomon equation](/hardening_microstructure/hollomon-equation.md)
- [necking](/formability_failure/necking.md)

[^R0212]: Work Hardening of Ultra-High-Strength Steels and Influence of Temperature on Their Strain Hardening Behaviour (S960MC and S1100) (2023), p. 40
