---
type: Operation
title: three dimensional modeling of surface area
description: Computing the developed surface area of an irregular non-axisymmetric part by revolving or slicing a 3-D CAD model, avoiding errors of splitting the shape into separate components.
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

Computing the developed surface area of an irregular non-axisymmetric part by revolving or slicing a 3-D CAD model, avoiding errors of splitting the shape into separate components.

# Key facts

- Surface area of non-axisymmetric products cannot be reliably summed from separate components, so a 3-D model is used with the AutoCAD area command.[^R0402]
- A 0.001 mm minor-axis line was used so thickness effects on surface area are negligible.[^R0402]

# Related concepts

- [surface area constancy](/process_design_simulation/surface-area-constancy.md)
- [blank design](/process_design_simulation/blank-design.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 165, 173, 176
