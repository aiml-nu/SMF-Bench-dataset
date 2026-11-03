---
type: Property
title: bending tolerance
description: Typical angular and dimensional tolerances achievable and recommended in sheet metal bending operations.
tags:
- bending
- tolerance
- angle
- flange
- sheet metal
- fit
aliases:
- bend tolerance
sources:
- id: R0173
  resource: /references/R0173.md
  title: An Engineers' Guide to Sheet Metal Bending
- id: R0180
  resource: /references/R0180.md
  title: 'Design Tips for Sheet Metal Bending: Best Techniques and Practices'
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Bending tolerance describes the dimensional and angular variation that sheet metal bending operations typically achieve. Values depend on the machine precision and bending method. Recommended tolerances for bend angle, flange height and clearance fits are given for part design.

# Key facts

### Angular tolerances
- Bend angles typically have a standard tolerance of ±1 degree, with high precision machines reaching ±0.5 degree [^R0173]
- Recommended air-bending angle tolerance is ±1°; bottoming is ±0.5° and coining ±0.25° [^R0180]

### Linear tolerances
- Bend length tolerance is typically ±0.20 mm per bend [^R0173]
- Standard linear bending tolerance is ±0.1 mm, high precision ±0.05 mm [^R0173]
- General tolerance for non-critical dimensions is ±0.5 mm, with ±0.25 mm for features needing tighter fit such as flange heights [^R0180]

### Fits
- Clearance fits of 0.1–0.3 mm are typical for easy assembly [^R0180]

# Practical guidance
- Specify air-bending angle tolerance of ±1°, bottoming ±0.5° and coining ±0.25° [^R0180]
- Use ±0.25 mm for flange heights where a tighter fit is needed, and ±0.5 mm for non-critical dimensions [^R0180]
- Allow clearance fits of 0.1–0.3 mm for easy assembly [^R0180]

# Related concepts

- [springback](/springback_residual/springback.md)
- [press brake](/tooling_equipment/press-brake.md)
- [air bending](/tooling_equipment/air-bending.md)
- [bottom bending](/plasticity/bottoming.md)
- [coining](/tooling_equipment/coining.md)

[^R0173]: An Engineers' Guide to Sheet Metal Bending (), p. 22, 23, 26
[^R0180]: Design Tips for Sheet Metal Bending: Best Techniques and Practices (), p. 34
