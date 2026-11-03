---
type: Property
title: lubrication amount
description: Mass of lubricant per unit blank surface area applied to the sheet, which influences friction and punch force in forming.
tags:
- lubrication
- friction
- sheet metal forming
- drawing oil
- punch force
- blankholder
sources:
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
- id: R0471
  resource: /references/R0471.md
  title: 'Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Lubrication amount is the mass of lubricant applied per unit area of the blank surface, applied to each side of the sheet. It strongly influences the load-carrying capacity of the lubricant film and the friction in forming. In production, the reported range for drawing oil is about 0.6 to 2.0 g/m2.[^R0471][^R0470]

# Key facts

### Production range
- Measured production lubrication amounts ranged between 0.6 and 2.0 g/m2 on both sides of the sheet.[^R0471]

### Friction
- Increasing lubrication from 0.6 to 2.0 g/m2 increased the velocity dependence of friction and lowered friction in the blankholder area from 0.15 to 0.14 on average.[^R0471]

### Punch force
- Increasing the lubrication amount from 0.6 g/m2 to 2.0 g/m2 decreases the punch force needed to form the top-hat section, both experimentally and in simulation.[^R0470]
- In the cross-die product, increasing the lubrication amount from 0.6 to 1.2 g/m2 decreases the punch force, indicating part of the contact load is carried by the lubricant.[^R0470]

### Process dependence
- In the front fender case, lubrication amount only affected part quality at high punch velocities, i.e. high stroke rates.[^R0471]

# Practical guidance
- Lubrication amount in the 0.6 to 2.0 g/m2 range can be used to reduce punch force and friction, with the effect on part quality mainly relevant at high stroke rates.[^R0471][^R0470]

# Related concepts

- [lubricant starvation](/tribology/lubricant-starvation.md)
- [load-carrying capacity of lubricant](/tribology/load-carrying-capacity-of-lubricant.md)
- [lubricant viscosity](/tribology/lubricant-viscosity.md)
- [friction coefficient](/tribology/friction-coefficient.md)
- [sliding velocity](/rate_temperature/sliding-velocity.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [tribology system](/tribology/tribology-system.md)

[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 13, 14
[^R0471]: Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality (2017), p. 3, 5, 7, 8
