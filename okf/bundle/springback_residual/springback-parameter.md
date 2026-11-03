---
type: Property
title: springback parameter
description: Dimensionless ratio of the outer-surface maximum bending strain to the yield strain, used to classify whether the outer surface is elastic or plastic during bending.
tags: []
sources:
- id: R0070
  resource: /references/R0070.md
  title: Analytical prediction of springback based on residual differential strain during sheet metal bending
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Dimensionless ratio of the outer-surface maximum bending strain to the yield strain, used to classify whether the outer surface is elastic or plastic during bending.

# Key facts

- When the springback parameter Sp is greater than 1 the outer surface is plastic; when less than 1 the outer surface is elastic.[^R0070]

# Equations

- $S_p = \frac{\varepsilon_{max}}{\varepsilon_o} = \frac{E t}{2 r \sigma_o}$ — Sp is the springback parameter; epsilon_max is maximum outer surface bending strain, epsilon_o is yield strain, E elastic modulus, t sheet thickness, r bend radius, sigma_o yield strength.[^R0070]

# Related concepts

- [springback](/springback_residual/springback.md)
- [yield strength](/plasticity/yield-strength.md)
- [elastic modulus](/plasticity/elastic-modulus.md)

[^R0070]: Analytical prediction of springback based on residual differential strain during sheet metal bending (2008), p. 2
