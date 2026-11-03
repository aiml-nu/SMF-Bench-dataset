---
type: Model
title: rate-dependent plasticity
description: Constitutive modelling of metals where plastic flow depends on strain rate, with plastic strain rate derived from a flow potential.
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

Constitutive modelling of metals where plastic flow depends on strain rate, with plastic strain rate derived from a flow potential.

# Key facts

- Plasticity caused by crystallographic slip in metals is inherently time-dependent from a dislocation dynamics viewpoint.[^R0104]
- For common metals the strain rate sensitivity coefficient 1/m is between 50 and 200, while values of 100 or more make the response nearly rate-independent.[^R0104]

# Equations

- $\dot{\varepsilon}^p=\dot{\varepsilon}_0\left(\frac{\sigma}{g}\right)^{m}$ — power-law plastic strain rate; sigma effective stress, g hardness function, m strain rate sensitivity exponent, epsilon0 reference strain rate[^R0104]

# Related concepts

- [johnson-cook model](/rate_temperature/johnson-cook-model.md)
- [viscoplasticity](/rate_temperature/viscoplasticity.md)
- [strain hardening](/hardening_microstructure/strain-hardening.md)

[^R0104]: Mechanics of Materials: Plasticity (2016), p. 13, 17
