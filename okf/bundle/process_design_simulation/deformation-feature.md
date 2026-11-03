---
type: Model
title: deformation feature
description: A sheet-metal feature created by deforming the base sheet through bends and walls, such as flanges, hems, beads, dimples, jogs, lances and louvers.
tags:
- sheet metal
- deformation feature
- bends
- walls
- feature classification
- BDFG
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
A deformation feature is a sheet-metal feature formed by deforming the base sheet through bends and walls. Examples include bends, flanges, jogs, hems, dimples, beads, crimps, ribs, embosses, louvers and lances [^R0402]. Such features are defined by basic deformation features (walls and bends) and their adjacency, recorded in a basic deformation features graph (BDFG) [^R0402].

# Key facts

### Creation methods
- Deformation features such as bends, flanges, jogs, hems, dimples, beads, crimps, ribs, embosses, louvers and lances are created by beading, bending, crimping, forming, folding, joggling, embossing, lancing and louvering [^R0402].

### Basic building blocks
- Deformation features are defined by basic deformation features (walls and bends) and their adjacency, captured in a basic deformation features graph (BDFG) [^R0402].
- A bend is classed as an end face of a bend when the end faces are cylindrical, conical, spherical or toroidal; otherwise the basic feature is a wall [^R0402].

### Classification by boundary shell faces
- Deformation features are classified by boundary shell face arrangement into interior, one side boundary, corner boundary and through boundary classes [^R0402].
- Pure deformation features have no interior shell faces, whereas partially cut and deformation features (lances, louvers) have interior shell faces [^R0402].

### Classification by bend curvature
- Features with all bends of the same curvature are simple bends (e.g., edge flange, 90 degree lance) [^R0402].
- Features with bends of opposite curvature are S-bends (e.g., jog, bead, dimple, louver) [^R0402].

# Equations
None given in the source notes.

# Related concepts

- [volumetric feature](/process_design_simulation/volumetric-feature.md)
- [bending](/plasticity/bending.md)
- [lancing](/tooling_equipment/lancing.md)
- [louvering](/tooling_equipment/louvering.md)
- [sheet metal feature recognition](/process_design_simulation/sheet-metal-feature-recognition.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 39, 40, 41, 46, 47, 48
