---
type: Property
title: stress exponent
description: Power-law exponent n in creep; its value identifies the active deformation mechanism (about 4 for solute-drag creep and about 2 to 2.5 for grain-boundary sliding creep in AA5083).
tags: []
sources:
- id: R0424
  resource: /references/R0424.md
  title: Deformation mechanisms in superplastic AA5083 materials
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Power-law exponent n in creep; its value identifies the active deformation mechanism (about 4 for solute-drag creep and about 2 to 2.5 for grain-boundary sliding creep in AA5083).

# Key facts

- In fine-grained AA5083 at 450 C, the stress exponent is about 3.8 to 4.0 at the fastest rate (1e-2 per s), suggesting solute-drag creep, and falls to 2.4 to 2.7 at lower rates, suggesting grain-boundary sliding creep.[^R0424]
- The coarse-grained DC-D-HB material shows stress exponents from 4.1 down to 3.3 with decreasing strain rate, consistent with solute-drag creep.[^R0424]

# Equations

- $\dot{\varepsilon}=A\frac{\sigma^{n}}{E}\left(\frac{b}{d}\right)^{p}\exp\left(-\frac{Q_c}{RT}\right)$ — Steady-state creep rate: A material constant, sigma flow stress, E modulus, b Burgers vector, d grain size, p grain-size exponent, Q_c creep activation energy, R gas constant, T absolute temperature.[^R0424]

# Related concepts

- [strain rate sensitivity](/rate_temperature/strain-rate-sensitivity.md)
- [solute-drag creep](/rate_temperature/solute-drag-creep.md)
- [grain-boundary sliding creep](/rate_temperature/grain-boundary-sliding-creep.md)
- [activation energy for creep](/rate_temperature/activation-energy-for-creep.md)

[^R0424]: Deformation mechanisms in superplastic AA5083 materials (2005), p. 4
