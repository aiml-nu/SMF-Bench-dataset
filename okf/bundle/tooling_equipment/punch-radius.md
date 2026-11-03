---
type: Property
title: punch radius
description: Punch radius is the radius of the punch nose and corner/edge, controlling strain, splitting, contact pressure, springback and punch load in forming.
tags:
- punch radius
- springback
- skid lines
- splitting
- contact pressure
- deep drawing
sources:
- id: R0379
  resource: /references/R0379.md
  title: An Analysis of Draw-Wall Wrinkling in a Stamping Die Design
- id: R0393
  resource: /references/R0393.md
  title: 'Factors Affecting on Springback in Sheet Metal Bending: A Review'
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
- id: R0518
  resource: /references/R0518.md
  title: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Punch radius refers to the corner and edge radii of the punch over which the sheet is bent or drawn. Its size governs local strain, the risk of splitting at the punch edge, and contact pressure at the punch peak. It also influences springback and punch load.

# Key facts

### Splitting and strain
- Small punch corner or edge radii, together with complex geometry, caused a split along the top edge of a stepped cup; increasing the radii avoided the splitting [^R0379]
- Larger punch nose radius reduces the risk of tearing at the punch corner [^R0379][^R0402]
- Sheet strain for a given thickness increases as the punch radius decreases, since strain grows with the ratio of sheet thickness to tool radius [^R0518]

### Contact pressure and skid lines
- A small punch radius produces high contact pressure at the punch peak and strongly promotes skid lines [^R0518]
- Punch radius has a critical influence on skid line characteristics because the high contact pressure at the punch peak increases geometric deviations in that area [^R0518]
- At a 14 mm punch radius the maximum contact pressure decreases by 27.7% from nominal, while steady-state pressure changes by less than 1% [^R0463]
- Larger radius lowers the transient peak contact pressure but not the steady-state one [^R0463]

### Springback and load
- In V-bending FE analysis the valley springback angle decreases with increasing punch radius [^R0393]
- Larger punch radius generally reduces valley springback and increases die-lip springback [^R0393]
- In high strength steel V-bending, increasing the punch corner radius increases springback, while increasing sheet thickness reduces it [^R0393]
- In V-die bending, increasing punch radius increases the punch load [^R0393]

# Practical guidance
- Punch radius should be at least four to eight times the sheet thickness for steel and eight to ten times for aluminium [^R0402]

# Related concepts

- [die radius](/tooling_equipment/die-radius.md)
- [tearing](/quality_defects/tearing.md)
- [springback](/springback_residual/springback.md)
- [punch load](/process_design_simulation/punch-load.md)
- [die clearance](/tooling_equipment/punch-die-clearance.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [transient contact pressure response](/tooling_equipment/transient-contact-pressure-response.md)
- [skid line](/quality_defects/skid-line.md)
- [blank holder force](/tooling_equipment/blank-holder-force.md)
- [skid line limit diagram](/formability_failure/skid-line-limit-diagram.md)

[^R0379]: An Analysis of Draw-Wall Wrinkling in a Stamping Die Design (2002), p. 4, 5
[^R0393]: Factors Affecting on Springback in Sheet Metal Bending: A Review (2014), p. 3, 4
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 98
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 10
[^R0518]: Prediction and assessment of skid line formation during deep drawing of sheet metal components by using FEM simulation (2021), p. 2, 4
