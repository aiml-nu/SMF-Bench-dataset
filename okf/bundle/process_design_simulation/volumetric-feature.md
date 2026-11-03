---
type: Model
title: volumetric feature
description: Sheet-metal feature created by removing material from the base sheet (cutting, punching, blanking, notching) and characterised by a 2D profile, shared end faces and created shell faces.
tags: []
sources:
- id: R0402
  resource: /references/R0402.md
  title: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein)
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Sheet-metal feature created by removing material from the base sheet (cutting, punching, blanking, notching) and characterised by a 2D profile, shared end faces and created shell faces.

# Key facts

- Volumetric features such as holes, slots, cutouts, vents, notches and clips are created by material removal operations such as cutting, punching, shearing, nibbling and blanking.[^R0402]
- A volumetric feature is classified by its 2D profile, its shared end faces (SEFs, shared with the base sheet) and its created shell faces (CSFs, newly formed by shearing).[^R0402]
- Volumetric features are classified as interior if the 2D profile is closed and lies fully inside the part outer boundary, and as boundary if the profile is open and shares part of the outer boundary.[^R0402]
- A polygonal volumetric feature is regular if all edges have equal length and all adjacent edge angles are equal; an angle between adjacent edges above 180 degrees makes the feature concave, otherwise convex.[^R0402]

# Related concepts

- [blanking](/tooling_equipment/blanking.md)
- [piercing](/tooling_equipment/piercing.md)
- [deformation feature](/process_design_simulation/deformation-feature.md)
- [sheet metal feature recognition](/process_design_simulation/sheet-metal-feature-recognition.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 35, 36, 37
