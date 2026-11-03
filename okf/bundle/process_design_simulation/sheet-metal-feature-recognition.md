---
type: Operation
title: sheet metal feature recognition
description: Automatic identification of design features (shearing, bending, deep drawing) of sheet-metal parts from CAD models to support die design and manufacturability checks.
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

Automatic identification of design features (shearing, bending, deep drawing) of sheet-metal parts from CAD models to support die design and manufacturability checks.

# Key facts

- Sheet-metal design features are commonly grouped into shearing features, bending features and deep drawing features.[^R0402]
- Feature extraction methods are constructive solid geometry (CSG) and boundary representation (B-rep); B-rep stores faces, edges and vertices plus their topology, and is the explicit representation most used.[^R0402]
- Decisions made at the part design stage determine an estimated 70 to 80 percent of manufacturing productivity, so checking features early is valuable.[^R0402]
- Most earlier feature recognition systems handled only simple geometry, required expert operation, and could not reliably recognise complex intersecting features from solid models.[^R0402]

# Related concepts

- [manufacturability assessment](/process_design_simulation/manufacturability-assessment.md)
- [volumetric feature](/process_design_simulation/volumetric-feature.md)
- [deformation feature](/process_design_simulation/deformation-feature.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 52, 53, 54, 55, 56
