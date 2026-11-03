---
type: Practice
title: manufacturability assessment of sheet metal parts
description: Rule-based checking of sheet metal part design features against minimum forming and cutting limits so that parts can be produced without defects.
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

Rule-based checking of sheet metal part design features against minimum forming and cutting limits so that parts can be produced without defects.

# Key facts

- Minimum blank width is set to 1.5 times the sheet thickness when the blank width is below that value.[^R0402]
- Circular hole diameters are accepted for tin, copper, brass, stainless steel and aluminum when the diameter is at least 1.3 times the sheet thickness (with a 0.5 mm lower bound).[^R0402]
- Minimum distance between two holes should be at least 2.0 times the sheet thickness, and edge-to-hole distance below 2.0 times thickness is increased to 2.0 times thickness.[^R0402]
- Minimum internal or external corner radius should be at least 0.9 times the sheet thickness.[^R0402]

# Related concepts

- [bend radius](/springback_residual/bend-radius.md)
- [blank size](/process_design_simulation/blank-size.md)
- [hole flanging](/formability_failure/hole-flanging.md)

[^R0402]: AI Applications in Sheet Metal Forming (eds. S. Kumar, H.M.A. Hussein) (2017), p. 64
