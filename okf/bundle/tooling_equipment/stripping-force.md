---
type: Property
title: stripping force
description: Stripping force is the force required to pull the punch back out of the punched or cut strip, and it varies with material, clearance, lubrication, galling and tool sharpness.
tags:
- stripping force
- punching
- stripper
- galling
- lubrication
- die design
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0410
  resource: /references/R0410.md
  title: 'Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Stripping force is the force needed to withdraw the punch from the punched material or to strip the strip material off the punch. It is caused by springback grip and friction, including cold welding and galling. It is used to select stripper springs and to estimate stress on the stripper.[^R0410][^R0402]

# Key facts
### Magnitude
- Stripping force is generally expressed as a percentage of the punching force and changes strongly with material type and clearance.[^R0410]
- Stripping force is generally taken as 10 percent of punch force in the die life model.[^R0402]
- Dry punching can raise stripping force to about 25 percent of punching force after seven holes, until the punch surface smooths.[^R0410]

### Influencing factors
- Stripping force depends on strip type and thickness, lubrication, galling or metal pickup on the punch, and sharpness of punch and die.[^R0402]
- A good die-cutting lubricant substantially reduces stripping force.[^R0410]
- Dynamic stripping force rises with punch-die clearance and with material buildup near the punch cutting edge.[^R0410]
- A rectangular load curve indicates favorable punching.[^R0410]

# Practical guidance
- Use a good die-cutting lubricant to reduce stripping force, especially in dry punching.[^R0410]
- Keep the punch surface smooth and avoid material buildup near the cutting edge to limit stripping force.[^R0410][^R0402]

# Related concepts

- [progressive die](/tooling_equipment/progressive-die.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [punch force](/process_design_simulation/punch-force.md)
- [stripper](/tooling_equipment/stripper.md)
- [clearance](/tooling_equipment/clearance.md)
- [lubrication](/tribology/lubrication.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 99, 231
[^R0410]: Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 3, 8, 9, 11
