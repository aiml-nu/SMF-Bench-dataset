---
type: Equipment
title: die radius
description: The die edge radius in sheet metal forming, which governs springback, punch load, material flow and peak contact pressure.
tags:
- die radius
- springback
- bending
- deep drawing
- tool wear
- sheet metal
sources:
- id: R0360
  resource: /references/R0360.md
  title: Finite Element Analysis of Sheet Metal Forming Process
- id: R0393
  resource: /references/R0393.md
  title: 'Factors Affecting on Springback in Sheet Metal Bending: A Review'
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0463
  resource: /references/R0463.md
  title: Contact pressure evolution and its relation to wear in sheet metal forming
- id: R0506
  resource: /references/R0506.md
  title: 'VDA 238-100: Plate Bending Test for Metallic Materials (Plättchen-Biegeversuch für metallische Werkstoffe)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The die radius is the radius of the die edge over which the sheet is bent or drawn. It influences springback, the load needed to deform the sheet, and material flow. Its effect is commonly expressed relative to sheet thickness (R/t). Recommended values depend on material and thickness.

# Key facts

### Springback
- A larger die radius causes springback to increase [^R0360].
- In V-die bending, the springback angle is greater for tools with larger die radius [^R0393].
- After a certain level, springback angle increases as R/t increases; FE studies covered R/t from 1.0 to 5.0 [^R0393].

### Load, stress and contact pressure
- In V-die bending, increasing the die radius decreases the load needed to deform the sheet while increasing maximum stress in the curved region [^R0360].
- A larger die radius reduces peak contact pressure; the transient maximum pressure changes more than twice as much as the steady-state value [^R0463].

### Material flow and tool wear
- Punch and die radii should be designed to keep smooth material flow and good final product quality [^R0360].
- Choosing the largest feasible die radius is recommended to reduce tool wear [^R0463].

### Selection by material and thickness
- In a small plate bending test, the die radius is selected by material and specimen thickness: 0.2 mm for aluminum alloys with t up to 2.0 mm, 0.4 mm for aluminum with t above 2.0 mm, and 0.4 mm for steel [^R0506].
- In automated testing, the robot selects the die matching the measured specimen thickness [^R0506].
- One source recommends a die radius of four to six times sheet thickness for steel and five to ten times thickness for stainless steel and aluminium [^R0402]. These recommendations differ from the small plate bending test values [^R0506][^R0402].

# Equations
None given in the notes.

# Practical guidance
- Choose the largest feasible die radius to reduce tool wear [^R0463].
- Design punch and die radii to keep smooth material flow and good product quality [^R0360].
- Select die radius by material and thickness, e.g. 0.2 mm for aluminum up to 2.0 mm thick, 0.4 mm for thicker aluminum and for steel, in the small plate bending test [^R0506].
- Consider a die radius of four to six times thickness for steel and five to ten times for stainless steel and aluminium [^R0402].

# Related concepts

- [springback](/springback_residual/springback.md)
- [punch radius](/tooling_equipment/punch-radius.md)
- [punch load](/process_design_simulation/punch-load.md)
- [sliding-sticking condition](/tribology/sliding-sticking-condition.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [die opening](/springback_residual/die-opening.md)
- [limiting draw ratio](/formability_failure/limiting-draw-ratio.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [bend ratio](/springback_residual/bend-radius-to-thickness-ratio.md)
- [contact pressure](/tribology/contact-pressure.md)
- [small plate bending test](/testing_characterisation/small-plate-bending-test.md)
- [roller distance](/testing_characterisation/roller-distance.md)

[^R0360]: Finite Element Analysis of Sheet Metal Forming Process (2009), p. 4, 9, 10
[^R0393]: Factors Affecting on Springback in Sheet Metal Bending: A Review (2014), p. 2, 3
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 98
[^R0463]: Contact pressure evolution and its relation to wear in sheet metal forming (2008), p. 8
[^R0506]: VDA 238-100: Plate Bending Test for Metallic Materials (Plättchen-Biegeversuch für metallische Werkstoffe) (2020), p. 12, 15
