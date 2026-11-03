---
type: Model
title: pressure sharing model
description: Mixed-regime friction model assuming film thickness equals roughness, with part of the pressure carried by the lubricant film and the rest by asperity contact; best agreed with wax drawing data.
tags: []
sources:
- id: R0455
  resource: /references/R0455.md
  title: Friction and Lubrication in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Mixed-regime friction model assuming film thickness equals roughness, with part of the pressure carried by the lubricant film and the rest by asperity contact; best agreed with wax drawing data.

# Key facts

- The pressure sharing model agreed better with measured friction in wax-lubricated strip drawing than the constant pressure model.[^R0455]
- Its remaining overestimate of friction at small die angles can be reduced by correcting for thermal softening of the lubricant.[^R0455]

# Equations

- $\mu = \beta\,\mu_{l} + (1-\beta)\,\mu_{b}$ — Overall friction coefficient; beta is the fraction of pressure carried by the lubricant film, mu_l the valley (thick film) coefficient, and mu_b the boundary coefficient, equation (27) in source.[^R0455]

# Related concepts

- [mixed lubrication regime](/tribology/mixed-lubrication-regime.md)
- [constant pressure model](/tribology/constant-pressure-model.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)

[^R0455]: Friction and Lubrication in Sheet Metal Forming (1978), p. 173, 174
