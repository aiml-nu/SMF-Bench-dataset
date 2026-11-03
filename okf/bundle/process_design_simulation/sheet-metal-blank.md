---
type: Property
title: sheet metal blank
description: Flat sheet portion from which a stamped or folded part is formed; for cost estimation it is reconstructed from the 3D folded shape by flattening developable and non-developable faces.
tags: []
sources:
- id: R0544
  resource: /references/R0544.md
  title: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Flat sheet portion from which a stamped or folded part is formed; for cost estimation it is reconstructed from the 3D folded shape by flattening developable and non-developable faces.

# Key facts

- For cost estimation the blank is obtained by a simplified reverse-engineering approach starting from the 3D folded and deformed shape of the final component.[^R0544]
- Blank geometry is characterised by bounding box width and length, sheet thickness, blank perimeter, and stamping area used as cost drivers.[^R0544]
- Components with deep drawing features, where deformation depth exceeds the diagonal of the relative flattening, are excluded because the method does not account for deep drawing energy or tonnage.[^R0544]

# Equations

- $\text{BlankVolume} = \text{BlankLength} \cdot \text{BlankWidth} \cdot \text{SheetmetalThickness}$ — Volume of the rectangular blank bounding box; thickness is the sheet thickness.[^R0544]

# Related concepts

- [surface flattening](/process_design_simulation/surface-flattening.md)
- [feature recognition](/process_design_simulation/feature-recognition.md)
- [raw material cost](/economics_sustainability/raw-material-cost.md)

[^R0544]: An Analytical Cost Estimation Approach for Generic Sheet Metal 3D Models (2019), p. 3, 4, 6, 8
