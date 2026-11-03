---
type: Model
title: non-associative plasticity
description: Flow rule in which plastic strain rate is normal to a plastic potential distinct from the yield surface, needed for dilatant materials.
tags: []
sources:
- id: R0104
  resource: /references/R0104.md
  title: 'Mechanics of Materials: Plasticity'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flow rule in which plastic strain rate is normal to a plastic potential distinct from the yield surface, needed for dilatant materials.

# Key facts

- Non-associative flow is needed for pressure-dependent dilatant materials with internal friction, such as rocks, soils and high-strength steels with strength-differential effect.[^R0104]
- The dilatancy factor is the ratio of volumetric to shear part of plastic strain rate.[^R0104]

# Equations

- $\dot{E}^p=\dot{g}\,\frac{\partial p}{\partial T}$ — non-associative flow rule with plastic potential p[^R0104]

# Related concepts

- [associated flow rule](/plasticity/associated-flow-rule.md)
- [drucker-prager yield criterion](/plasticity/drucker-prager-yield-criterion.md)

[^R0104]: Mechanics of Materials: Plasticity (2016), p. 10, 11
