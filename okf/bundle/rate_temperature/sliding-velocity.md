---
type: Property
title: sliding velocity
description: Relative sliding speed between tool and sheet blank, which influences the coefficient of friction (COF) in forming.
tags:
- sliding velocity
- friction
- coefficient of friction
- lubrication
- sheet metal forming
- temperature
sources:
- id: R0471
  resource: /references/R0471.md
  title: 'Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality'
- id: R0475
  resource: /references/R0475.md
  title: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Sliding velocity is the relative speed between the tool and the sheet blank during forming. It affects friction, and its effect on the coefficient of friction (COF) depends on plastic strain, lubricant amount and temperature. The sources describe its influence on COF in qualitative and experimental terms.

# Key facts

### Effect on friction
- Friction velocity dependence increases with plastic strain, giving lower friction at higher velocity [^R0471]
- Increasing sliding velocity slightly lowers the COF, and the effect is most strong at higher strain [^R0471][^R0475]
- Lubrication amount changes friction only in areas with relative sliding velocities above 50 mm/s [^R0471]

### Experimental observations
- Increasing sliding velocity from 1 to 5 mm/s slightly decreased the average COF of both aluminum alloys at identical pressure and temperature [^R0475]
- The decrease of COF at higher sliding velocity was more significant at 100 °C than at room temperature [^R0475]

# Practical guidance
- Lubricant amount matters for friction mainly where relative sliding velocity exceeds 50 mm/s [^R0471]

# Related concepts

- [friction coefficient](/tribology/friction-coefficient.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [lubrication amount](/tribology/lubrication-amount.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [surface temperature](/tribology/surface-temperature.md)

[^R0471]: Friction and lubrication modelling in sheet metal forming: Influence of lubrication amount, tool roughness and sheet coating on product quality (2017), p. 5, 7
[^R0475]: Tribological investigations on aluminum alloys at different contact conditions for simulation of deep drawing processes (2021), p. 8
