---
type: Process
title: hydrodynamic deep drawing assisted by radial pressure
description: A one-stage sheet hydroforming variant that draws conical-cylindrical cups using a liquid pressure chamber, with a controlled pressure path and pre-bulging.
tags:
- hydroforming
- deep drawing
- conical cups
- fluid pressure
- sheet metal
- pressure path
sources:
- id: R0406
  resource: /references/R0406.md
  title: 'Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Hydrodynamic deep drawing assisted by radial pressure is a sheet forming process in which fluid pressure acts on the blank in a die chamber together with radial pressure to form conical-cylindrical cups in one stage. The pressure path controls thinning, necking and bursting. Conical cups are difficult to produce by conventional drawing, which this process addresses.[^R0406]

# Key facts

### Pressure path and pre-bulging
- A pre-bulging pressure of 2 MPa was applied before the punch moved; the pressure was then ramped linearly to a constant maximum held by a control valve.[^R0406]
- The viscous pressure medium is strain-rate sensitive, so punch velocity (200 mm/min used) affects internal pressure generation and the slope of the pressure path.[^R0406]

### Forming difficulty and pressure requirements
- Conical cups are hard to draw conventionally because the small punch-tip contact area causes high stress and bursting, and the free blank wrinkles.[^R0406]
- The forming pressure required for the studied conical parts was low, with maximum pressure around 5.5 MPa for the lightning-industry part, compared with other hydroforming methods.[^R0406]
- Parts drawn with too-low maximum fluid pressure burst in the punch-nose contact area; at low pressure the process behaves like conventional deep drawing.[^R0406]

### Effect of maximum fluid pressure
- Increasing the maximum fluid pressure reduces necking and thinning in the critical conical region, but above about 25 MPa for part A further pressure gives little additional benefit.[^R0406]
- Punch force rises with maximum fluid pressure, so higher pressure requires a larger press tonnage.[^R0406]

### Blank geometry
- The drawing ratio of conical parts is the blank diameter divided by the minimum diameter of the conical portion; a smaller blank diameter allows forming at lower pressure.[^R0406]

# Equations
- Drawing ratio: $\beta = D_0 / d_{min}$, where $D_0$ is the blank diameter and $d_{min}$ is the minimum diameter of the conical portion.[^R0406]

# Practical guidance
- Apply a pre-bulging pressure of about 2 MPa before the punch moves, then ramp pressure linearly to a constant maximum held by a control valve.[^R0406]
- Keep maximum fluid pressure above the burst-prone low range; for part A, pressure above about 25 MPa gives little further benefit against necking and thinning.[^R0406]
- Use a smaller blank diameter to lower the forming pressure, and check press tonnage against the rising punch force.[^R0406]

# Related concepts

- [sheet hydroforming](/plasticity/sheet-hydroforming.md)
- [wrinkling](/quality_defects/wrinkling.md)
- [bursting](/formability_failure/bursting.md)
- [necking](/formability_failure/necking.md)
- [thinning](/formability_failure/sheet-thinning.md)
- [drawing ratio](/process_design_simulation/drawing-ratio.md)
- [blank holder friction](/tribology/blank-holder-friction.md)

[^R0406]: Metal Forming: Process, Tools, Design (ed. M. Kazeminezhad) (2012), p. 73, 79, 80, 81, 83, 85, 86, 88, 89
