---
type: Property
title: distributed load
description: Load applied on surfaces; its magnitude refers to the undeformed reference area while its direction refers to the spatial frame.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Load applied on surfaces; its magnitude refers to the undeformed reference area while its direction refers to the spatial frame.

# Key facts

- The direction of a distributed load is given in a spatial local or global coordinate system, but its magnitude refers to the undeformed reference area.[^R0077]
- The true force on the current area da relates to the specified load on the material area dA by f da = F dA.[^R0077]
- A pressure load acts normal to the current surface, and the nominal traction equals the first Piola-Kirchhoff stress times the undeformed normal.[^R0077]
- For plane stress the area effect of out-of-plane thickness change is included explicitly, and for axial symmetry the circumference change is included in the load expression.[^R0077]

# Equations

- $F = P n_0$ — Nominal traction F from first Piola-Kirchhoff stress P and undeformed surface normal n_0.[^R0077]
- $F = p\, n\, \frac{da}{dA}$ — Pressure load expressed per unit undeformed area, where p is pressure, n the current normal and da/dA the area ratio.[^R0077]

# Related concepts

- [rigid motion suppression](/process_design_simulation/rigid-motion-suppression.md)
- [contact analysis](/process_design_simulation/contact-analysis.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 376, 377
