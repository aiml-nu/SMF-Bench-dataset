---
type: Property
title: mesh quality
description: Measure of how close elements are to equilateral shape and how gradually sizes change; used to guide smoothing and diagonal exchange.
tags: []
sources:
- id: R0577
  resource: /references/R0577.md
  title: 'Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Measure of how close elements are to equilateral shape and how gradually sizes change; used to guide smoothing and diagonal exchange.

# Key facts

- Element quality is defined as the ratio of the inscribed-circle diameter to the encircling-circle diameter; it equals 0.5 for an equilateral triangle and is below 0.5 otherwise.[^R0577]
- Good meshes need sufficient element density, near-equilateral elements, and gradual size transitions so that a small element is not adjacent to a large one.[^R0577]

# Equations

- $q_e = d_e^{ins}/d_e^{enc}$ — quality factor of element e, ratio of inscribed to encircling circle diameters[^R0577]

# Related concepts

- [barycentric smoothing](/process_design_simulation/barycentric-smoothing.md)
- [exchange of diagonal](/process_design_simulation/exchange-of-diagonal.md)
- [mesh generation](/process_design_simulation/mesh-generation.md)

[^R0577]: Chapter 12: recent research topics - in Metal Forming Analysis (R.H. Wagoner, J.-L. Chenot) (2001), p. 4, 5, 6
