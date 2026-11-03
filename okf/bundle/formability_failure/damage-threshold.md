---
type: Property
title: damage threshold
description: Equivalent plastic strain below which no damage evolves; damage evolution is switched on only when the threshold is exceeded.
tags: []
sources:
- id: R0407
  resource: /references/R0407.md
  title: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Equivalent plastic strain below which no damage evolves; damage evolution is switched on only when the threshold is exceeded.

# Key facts

- In the Lemaitre-Chaboche damage evolution a Heaviside function of equivalent plastic strain minus threshold p_D ensures damage evolves only for ep at or above p_D.[^R0407]
- In the model with Fd, damage can occur only if the stress or elastic strain reaches a threshold criterion g(T,Fd) at or above zero.[^R0407]

# Related concepts

- [continuum damage mechanics](/formability_failure/continuum-damage-mechanics.md)
- [damage variable](/formability_failure/damage-variable.md)

[^R0407]: Multiscale Modelling in Sheet Metal Forming (ed. D. Banabic) (2016), p. 336, 341
