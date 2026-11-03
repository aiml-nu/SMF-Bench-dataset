---
type: Model
title: multi-factor friction model
description: Physically based friction model (generated in TriboForm) that gives local COF from topography, contact pressure, velocity, temperature and lubricant for FE forming simulation.
tags: []
sources:
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Physically based friction model (generated in TriboForm) that gives local COF from topography, contact pressure, velocity, temperature and lubricant for FE forming simulation.

# Key facts

- In the study the MFFM generally improved prediction of forming force, thickness variation and final geometry compared with constant-COF Coulomb models.[^R0475]
- The MFFM requires COF data at various contact conditions, 3D surface topographies of tool and sheet, and lubricant type and amount.[^R0475]
- The MFFM accounts for real contact area evolution using force balance, volume and energy conservation, with local COF equal to total shear stress divided by nominal contact pressure.[^R0475]

# Equations

- $\mu_{\text{local}} = \frac{\tau_{\text{total}}}{p_{\text{nominal}}}$ — Local COF equals total interfacial shear stress divided by nominal contact pressure, evaluated per contact patch.[^R0475]

# Related concepts

- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [surface topography](/tribology/surface-topography.md)
- [coulomb friction model](/tribology/coulomb-friction-model.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)

[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 4, 5, 11
