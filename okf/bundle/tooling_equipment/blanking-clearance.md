---
type: Property
title: blanking clearance
description: Blanking clearance is the gap between punch and die cutting edges, typically set as a percentage of sheet thickness, and it governs edge quality, burr, blanking force and tool life.
tags:
- blanking
- clearance
- burr
- punch-die gap
- tool wear
- sheet metal
sources:
- id: R0141
  resource: /references/R0141.md
  title: 'Metalforming Design Handbook: Cost Effective Design Principles'
- id: R0511
  resource: /references/R0511.md
  title: An experimental study for the effect of different clearances on burr, smooth-sheared and blanking force on aluminium sheet metal
- id: R0515
  resource: /references/R0515.md
  title: Analysis of the Influence of Blanking Clearance on the Wear of the Punch, the Change of the Burr Size and the Geometry of the Hook Blanked in the Hardened Steel Sheet
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Blanking clearance is the gap between the punch and die cutting edges in blanking, usually expressed as a percentage of sheet thickness. It must exist for blanking to occur and strongly influences burr size, smooth-sheared depth, blanking force and tool life. The suitable value depends on sheet thickness, material and tensile strength.

# Key facts

### Burr and edge quality
- Increasing clearance from 5% to 10% of sheet thickness raised average burr height by about 63%, and a further 5% increase raised it by about 12% more [^R0515]
- The lowest initial burr was obtained at 5% clearance and the highest at 15%, but burr increase with cuts was largest at 5% clearance [^R0515]
- On very hard materials pulldown is negligible and the sheared edge may be only about 10% of material thickness [^R0141]
- Softer materials show more pulldown and a greater sheared edge [^R0141]
- Decreasing clearance increases smooth-sheared depth in aluminium blanking tests [^R0511]
- In aluminium tests, burr heights for clearances from 0.009 to 0.287 mm were approximately the same at all diameters [^R0511]

### Force and tool life
- Decreasing clearance increases punch force in aluminium blanking tests [^R0511]
- Less than usual clearance increases the blanking pressure required and produces double breakage on the blanked edge [^R0141]
- Low clearance causes more intensive wear of the blanking edge of the punch [^R0515]
- Clearance strongly influences die or punch life, blanking force, unloading force and dimensional precision [^R0511]

### Material and test ranges
- Tests in 0.5 mm hardened C45 sheet (55 HRC) used clearances of 5%, 10% and 15% of sheet thickness [^R0515]
- On ferrous materials the punch-to-die clearance should be about 8% to 10% of material thickness, varying with hardness and thickness [^R0141]
- In steel sheets with high hardness the punching clearance should be considerably higher than for soft materials [^R0515]
- Suitable clearance changes with sheet thickness, material and tensile strength of the sheet [^R0511]

### Conflicting sources
- Sources disagree on the optimal value: one study concluded an ideal clearance of 0.12 mm when punch force and wear were considered [^R0511], while the ferrous guidance gives about 8% to 10% of thickness [^R0141], and the hardened-steel tests favour a higher clearance for high-hardness steel [^R0515].

# Equations
- Clearance expressed as a fraction of thickness: $c = \frac{g}{t}\times 100\%$, where $c$ is the clearance percentage, $g$ is the gap between punch and die edges, and $t$ is sheet thickness. Values cited: 5%, 10%, 15% [^R0515]; about 8% to 10% for ferrous materials [^R0141].

# Practical guidance
- Use about 8% to 10% of material thickness as the punch-to-die clearance for ferrous materials, adjusting for hardness and thickness [^R0141].
- Use a larger clearance for high-hardness steel than for soft materials [^R0515][^R0141].
- Avoid clearance below the usual value, since it raises blanking pressure, causes double breakage and increases punch edge wear [^R0141][^R0515].
- Where punch force and wear are weighed, an ideal clearance of 0.12 mm was reported in aluminium tests [^R0511].

# Related concepts

- [tool wear](/tooling_equipment/tool-wear.md)
- [blanked edge](/quality_defects/blanked-edge.md)
- [punching](/tooling_equipment/punching.md)
- [smooth-sheared zone](/quality_defects/smooth-sheared-zone.md)
- [burr](/quality_defects/burr.md)
- [punch force](/process_design_simulation/punch-force.md)
- [burr height](/quality_defects/burr-height.md)
- [springback](/springback_residual/springback.md)
- [hook geometry](/springback_residual/hook-geometry.md)

[^R0141]: Metalforming Design Handbook: Cost Effective Design Principles (2007), p. 9
[^R0511]: An experimental study for the effect of different clearances on burr, smooth-sheared and blanking force on aluminium sheet metal (2006), p. 1, 4
[^R0515]: Analysis of the Influence of Blanking Clearance on the Wear of the Punch, the Change of the Burr Size and the Geometry of the Hook Blanked in the Hardened Steel Sheet (2019), p. 1, 2, 5, 8, 9, 14
