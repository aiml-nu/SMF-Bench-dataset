---
type: Property
title: extrusion ratio
description: Extrusion ratio is the ratio of billet cross-sectional area to extruded product area, used to compute extrusion strain and pressure.
tags:
- extrusion
- extrusion ratio
- true strain
- billet
- extrusion pressure
- metal forming
sources:
- id: R0325
  resource: /references/R0325.md
  title: Metal forming processes (lecture slides)
- id: R0403
  resource: /references/R0403.md
  title: 'Metal Forming Processes: Fundamentals (Z. Huda)'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
The extrusion ratio is the ratio of the initial billet cross-sectional area to the cross-sectional area of the extruded product. It is used to compute the true (natural) strain in extrusion and sets the extrusion pressure. The sources summarize it as a measure of how much the billet cross-section is reduced.

# Key facts

### Definition and strain
- Extrusion ratio is defined as original billet area divided by extruded part area. [^R0403]
- True strain equals the natural log of the extrusion ratio. [^R0403]
- Natural strain in extrusion equals the natural log of the extrusion ratio. [^R0403]
- Extrusion ratio is r_e = A0/Af, where A0 is initial billet area and Af extruded area. [^R0325]

### Role
- The extrusion ratio sets the strain and extrusion pressure. [^R0325][^R0403]

# Equations
- Extrusion ratio: $r_e = \frac{A_0}{A_f}$, where $A_0$ is the initial billet cross-sectional area and $A_f$ is the extruded cross-sectional area. [^R0325]
- Extrusion ratio (alternate notation): $r_x = \frac{A_o}{A_f}$, where $A_o$ is the original billet area and $A_f$ is the extrudate area. [^R0403]
- Ideal true extrusion strain, with no friction or redundant work: $\varepsilon = \ln(r_e)$. [^R0325]
- True strain in extrusion: $\varepsilon = \ln r_x$. [^R0403]
- Natural strain, where $r_x$ is the extrusion ratio: $\varepsilon = \ln r_x$. [^R0403][^R0403]

# Related concepts

- [extrusion](/process_design_simulation/extrusion.md)
- [true strain](/plasticity/true-strain.md)
- [extrusion pressure](/plasticity/extrusion-pressure.md)
- [shape factor in extrusion](/process_design_simulation/shape-factor-in-extrusion.md)

[^R0325]: Metal forming processes (lecture slides) (), p. 29
[^R0403]: Metal Forming Processes: Fundamentals (Z. Huda) (2024), p. 138, 292
