---
type: Property
title: impact pressure
description: Very high pressure generated when two solid bodies collide at speed, computed from densities and longitudinal wave speeds.
tags:
- impact pressure
- collision
- shock
- wave speed
- elastic impact
- sheet metal
sources:
- id: R0428
  resource: /references/R0428.md
  title: High-Velocity Metal Forming
- id: R0444
  resource: /references/R0444.md
  title: Formability of steel sheet in high velocity impact
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Impact pressure is the very high pressure generated when two solid bodies collide at high velocity. It is computed from the densities and longitudinal wave speeds of the two bodies together with the impact velocity, using an elastic semi-infinite body model. Longitudinal wave speeds in most structural metals are about 7000 m/s.[^R0428][^R0444]

# Key facts

### Magnitude
- For aluminum-steel couples, an impact at 50 m/s generates about 500 MPa.[^R0428][^R0444]
- For steel-steel couples, an impact at 50 m/s generates about 1.4 GPa.[^R0428][^R0444]
- Common explosives can produce pressures on the order of 20 GPa without requiring impact.[^R0428]

### Wave speed
- Longitudinal wave speeds in most structural metals are about 7000 m/s (stated as on the order of 7000 m/s in one note).[^R0428][^R0444]

# Equations
- Impact pressure for two elastic semi-infinite bodies: $P=\frac{\rho_1\rho_2 C_1 C_2}{\rho_1 C_1+\rho_2 C_2}V_i$, where $P$ is impact pressure, $\rho_1,\rho_2$ are densities of bodies 1 and 2, $C_1,C_2$ are their longitudinal wave speeds, and $V_i$ is the impact velocity.[^R0428][^R0444]
- Longitudinal wave speed: $C=\sqrt{\frac{3K(1-\nu)}{\rho(1+\nu)}}$, where $C$ is longitudinal wave speed, $K$ is bulk modulus, $\nu$ is Poisson's ratio, and $\rho$ is density.[^R0428][^R0444]

# Practical guidance
- Impact pressures of this size should be considered when solid bodies collide at speed, since a 50 m/s impact already generates hundreds of MPa to over 1 GPa for the couples listed.

# Related concepts

- [coining](/tooling_equipment/coining.md)
- [impact welding](/process_design_simulation/impact-welding.md)
- [high-velocity forming](/process_design_simulation/high-velocity-forming.md)

[^R0428]: High-Velocity Metal Forming (2006), p. 2
[^R0444]: Formability of steel sheet in high velocity impact (2005), p. 2
