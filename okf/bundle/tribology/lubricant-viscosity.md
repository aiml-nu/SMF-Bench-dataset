---
type: Property
title: lubricant viscosity
description: Resistance of a lubricant to flow, which governs film thickness, load-carrying capacity and friction in sheet metal forming.
tags:
- lubricant
- viscosity
- film thickness
- friction
- viscosity index
- pressure-viscosity
sources:
- id: R0456
  resource: /references/R0456.md
  title: Drawbead Forces in Sheet Metal Forming
- id: R0470
  resource: /references/R0470.md
  title: 'Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime'
- id: R0476
  resource: /references/R0476.md
  title: Lubrication (AHSS Application Guidelines)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Viscosity is the resistance of a lubricant to flow. It depends strongly on pressure and temperature and governs the entrained film thickness. Higher viscosity raises the load-carrying capacity of the lubricant film and lowers friction, while viscosity falls as temperature rises.

# Key facts

### Pressure and temperature dependence
- The viscosity of a typical mineral oil doubles for each 35 MPa increase in pressure and halves for each 15 degree C rise in temperature [^R0456].
- Straight oil viscosity decreases with increasing temperature; the decrease between 40 °C and 100 °C is given by the oil viscosity index [^R0476].
- Pressure-induced viscosity increase raises the entrained film thickness and tends to increase friction in the work zone, while viscous and plastic heating tends to reduce friction [^R0456].

### Film thickness and load-carrying capacity
- Entrained film thickness increases with lubricant viscosity and forming speed and decreases with workpiece flow strength and tooling semi-angle in ironing with a conical entry [^R0456].
- The high viscosity lubricant PLS100T (about 90 mPa s) lowers the top-hat punch forces further than N6130 (about 23 mPa s), showing increased load-carrying capacity [^R0470].

### Friction and failure
- The mixed lubrication model predicts a lower local friction coefficient for a higher lubricant viscosity [^R0470].
- Reduced viscosity increases the risk of lubricant breakdown and galling, and raises friction [^R0476].

# Equations
- $h_1=\frac{3\mu V_1}{U_w\tan\theta}$ gives the entrained film thickness at the inlet-work zone boundary for an isoviscous lubricant at a conical entry [^R0456], where $h_1$ is the film thickness at the boundary, $\mu$ is the lubricant viscosity, $V_1$ is the inlet velocity, $U_w$ is the workpiece flow strength and $\theta$ is the conical semi-angle.

# Practical guidance
- Select a lubricant with higher viscosity where load-carrying capacity and friction reduction are needed, as shown by the PLS100T result compared with N6130 [^R0470].
- Avoid reduced viscosity from temperature rise, since it reduces film protection and increases the risk of galling [^R0476].

# Related concepts

- [lubrication regime](/tribology/lubrication-regime.md)
- [reynolds equation](/tribology/reynolds-equation.md)
- [friction](/tribology/friction.md)
- [load-carrying capacity of lubricant](/tribology/load-carrying-capacity-of-lubricant.md)
- [mixed lubrication](/tribology/mixed-lubrication.md)
- [hydrodynamic lubrication](/tribology/hydrodynamic-lubrication.md)
- [viscosity index](/tribology/viscosity-index.md)
- [coefficient of friction](/tribology/coefficient-of-friction.md)
- [die temperature](/rate_temperature/die-temperature.md)

[^R0456]: Drawbead Forces in Sheet Metal Forming (1978), p. 159, 160, 161, 166
[^R0470]: Multi-scale friction modeling for sheet metal forming: The mixed lubrication regime (2015), p. 13, 15
[^R0476]: Lubrication (AHSS Application Guidelines) (2021), p. 5, 6
