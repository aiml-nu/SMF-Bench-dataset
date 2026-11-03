---
type: Model
title: hydrostatic-boundary lubrication
description: Medium-pressure regime where closed lubricant pockets trapped in surface cavities carry part of the normal load as hydrostatic pressure, reducing the nominal friction coefficient with increasing pressure.
tags: []
sources:
- id: R0458
  resource: /references/R0458.md
  title: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Medium-pressure regime where closed lubricant pockets trapped in surface cavities carry part of the normal load as hydrostatic pressure, reducing the nominal friction coefficient with increasing pressure.

# Key facts

- Above about 45 MPa, the nominal coefficient decreases with pressure because some real contact zones connect to form closed lubricant pools where no lubricant flow is visible.[^R0458]
- In this model part of the normal force is carried by hydrostatic pressure q in the oil pockets and the rest by asperities, while shear stress within the lubricant pool is negligible.[^R0458]
- Experimentally, the hydrostatic pressure in trapped pockets was estimated to approach the real contact pressure (q approximately equal to p_re, about 52 MPa at 55 MPa average pressure), which is consistent with observations.[^R0458]

# Equations

- $\mu_N = \frac{\tau_{re} A_{re}}{p_{re} A_{re} + q A_{hp}} = \frac{\mu_{re}}{1 + q A_{hp}/(p_{re} A_{re})}$ — Nominal friction coefficient with pocket pressure: q hydrostatic pressure in pockets, A_hp total closed pocket area, A_re real contact area, p_re real contact pressure, mu_re boundary coefficient.[^R0458]

# Related concepts

- [boundary lubrication](/tribology/boundary-lubrication.md)
- [micro-plasto-hydrodynamic lubrication](/tribology/microplastohydrodynamic-lubrication.md)
- [lubricant pocket](/tribology/lubricant-pocket.md)
- [real contact area](/tribology/real-contact-area.md)

[^R0458]: Direct Observation of Contact Behaviour to Interpret the Pressure Dependence of the Coefficient of Friction in Sheet Metal Forming (1995), p. 3, 4
