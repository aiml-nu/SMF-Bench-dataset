---
type: Operation
title: partial cross-sectional heating
description: Partial cross-sectional heating heats one zone of a profile by induction while cooling another, creating a flow stress gradient that reduces springback and warping in three-roll push bending.
tags:
- partial heating
- springback
- warping
- three-roll push bending
- induction heating
- flow stress gradient
sources:
- id: R0550
  resource: /references/R0550.md
  title: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Partial cross-sectional heating heats one area of a profile cross-section by induction, with water-jet cooling of another zone, to create a flow stress gradient across the section. In three-roll push bending this gradient is used to reduce springback and warping. The heated zone has lower flow stress than the rest of the section.

# Key facts

### Springback
- Partial heating of one flange of an L-profile (40 mm wide, 2.5 mm thick, S500MC) in three-roll push bending reduces springback only above about 300 °C heating temperature, with a maximum reduction of 56% at 600 °C [^R0550]
- Heating above 300 °C is needed to shift the plastic zone into the heated area, lowering the bending moment and springback [^R0550]

### Warping
- Heating to 600 °C reduced warping by 76% relative to room temperature after saturation; 300 °C gave about 9% reduction [^R0550]
- Lower flow stress in the heated area shifts the stress-free fiber toward the compressive zone, which reduces tensile stresses and the torsion moment causing warping [^R0550]

### Study limits
- Partial heating was limited to 200 to 600 °C in this study because recrystallization was not considered [^R0550]

# Practical guidance
- Heat above about 300 °C to obtain a measurable springback reduction; higher temperatures (up to 600 °C in this study) give larger reductions [^R0550]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [stress free fiber](/springback_residual/stress-free-fiber.md)
- [springback](/springback_residual/springback.md)
- [warping in profile bending](/springback_residual/warping-in-profile-bending.md)
- [induction heating](/rate_temperature/induction-heating.md)

[^R0550]: Tube and Sheet Metal Forming Processes and Applications (ed. G. Centeno) (2022), p. 124, 125, 126, 127
