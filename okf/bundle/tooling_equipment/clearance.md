---
type: Property
title: clearance
description: Clearance is the gap between mating punch and die cutting edges in shearing, blanking and piercing, set as a fraction of sheet thickness and controlling edge quality, burr, tool life and force.
tags:
- clearance
- punch-die gap
- blanking
- piercing
- shearing
- burr
sources:
- id: R0152
  resource: /references/R0152.md
  title: 'ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes'
- id: R0317
  resource: /references/R0317.md
  title: 'Applied Metal Forming: Including FEM Analysis'
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
- id: R0410
  resource: /references/R0410.md
  title: 'Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming)'
- id: R0485
  resource: /references/R0485.md
  title: '2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Clearance is the gap between the punch and die cutting edges in shearing, blanking and piercing. It is expressed as a fraction of sheet thickness and depends on the material. The gap controls fracture quality, burr formation, tool life and force. [^R0403][^R0410]

# Key facts
### Quality and defects
- Proper clearance produces no secondary shear and minimum plastic deformation and burring; it is best found by trial and error since no exact formulas exist. [^R0410]
- Insufficient clearance produces secondary shear, requires more energy, and shortens tool life due to springback and cold welding to the punch and die; for harder materials it causes edge chipping. [^R0410]
- Excessive clearance causes extreme plastic deformation, a large burr, a high fracture angle, and premature edge breakdown because the material is stretched over the cutting edges. [^R0410]
- Clearance allows the sheet to deform plastically and roll over the edge before fracture occurs. [^R0403]
- Uniform clearance around the entire border is needed, so punches and dies should be aligned accordingly. [^R0152]
- Positive, zero, or negative clearance can be used; with zero clearance the most heavily sheared layer extends across the specimen thickness. [^R0317]
- Positive clearance causes the shear layer to form at an oblique angle. [^R0317]

### Typical values
- Clearance in shearing is typically 2 to 10 percent of material thickness and depends on sheet thickness, the specific process and the material. [^R0403]
- Recommended total diametral punching clearance is about 10 to 15 percent of thickness for mild steel, 12 to 18 percent for stainless steel, and 5 to 10 percent for soft aluminum. [^R0410]
- Example: for cold-rolled mild steel 4 mm thick with clearance allowance 0.075, the clearance is 0.3 mm. [^R0403]

### Dimensional and performance effects
- A punched hole shrinks slightly, normally by no more than 0.05 mm, which must be allowed for when high precision is required. [^R0410]
- Clearance affects tool life, shearing force and power. [^R0403]
- Clearance is one of the key variables in deep drawing. [^R0152]

### Modelling
- In the expert system the cutting clearance between punch and die is determined together with die angle and die land. [^R0402]
- Die clearance is shown as the gap between the punch and die edge in the blanking cross-section. [^R0485]

# Equations
- Clearance: $c = A_c \, t$, where $c$ is clearance (mm), $A_c$ is the clearance allowance (dimensionless, material dependent, e.g. 0.045 to 0.075) and $t$ is sheet thickness (mm). [^R0403]

# Practical guidance
- Find proper clearance by trial and error, since no exact formulas exist. [^R0410]
- Align punch and die so a uniform clearance is maintained around the entire border. [^R0152]
- Allow for hole shrinkage of up to about 0.05 mm where high precision is required. [^R0410]

# Related concepts

- [shearing](/tooling_equipment/shearing.md)
- [blanking](/tooling_equipment/blanking.md)
- [piercing](/tooling_equipment/piercing.md)
- [deep drawing](/process_design_simulation/deep-drawing.md)
- [partial shearing test](/testing_characterisation/partial-shearing-test.md)
- [shear band](/formability_failure/shear-band.md)
- [punch force](/process_design_simulation/punch-force.md)
- [compound die](/tooling_equipment/compound-die.md)
- [clearance allowance](/tooling_equipment/clearance-allowance.md)
- [secondary shear](/quality_defects/secondary-shear.md)
- [burr](/quality_defects/burr.md)
- [tool life](/tooling_equipment/tool-life.md)

[^R0152]: ME-215 Engineering Materials and Processes, Chapter 17: Sheet-Forming Processes (), p. 12, 35
[^R0317]: Applied Metal Forming: Including FEM Analysis (2010), p. 271, 272, 273
[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 190
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 200, 202, 206
[^R0410]: Principles of Shearing, Blanking, and Piercing (ASM Handbook Vol. 14B, Metalworking: Sheet Forming) (2006), p. 2, 3
[^R0485]: 2.008 (S25) Lecture 20: Metal Deforming: Forging, Extrusion, Sheet Metal: Processes and Equipment (2025), p. 24
