---
type: Property
title: curvature
description: Curvature is the local measure of how strongly a sheet metal mid-line or surface bends, equal to the reciprocal of the osculating radius.
tags:
- curvature
- bending
- sheet metal
- radius
- laser scan
- english wheel
sources:
- id: R0211
  resource: /references/R0211.md
  title: Mini English Wheel
- id: R0273
  resource: /references/R0273.md
  title: 'Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets'
- id: R0512
  resource: /references/R0512.md
  title: A robust prediction method of surface deflection using stoning simulation and curvature analysis
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Curvature describes the degree of bend in a formed sheet or a local curve/surface. It is the reciprocal of the osculating circle radius and is used to characterise panel shape and surface deflection. For a parametric curve it is the magnitude of the second derivative of position with respect to arc length. [^R0512][^R0273]

# Key facts
### Forming process
- Curvature increases with the number of passes and applied pressure. [^R0211]
- Each pass through the English wheel gradually enhances the curvature of the sheet. [^R0211]
- The more passes made on the marked area, the more pronounced the curve becomes. [^R0211]
- Keeping the passes as parallel as possible produces a smooth curve. [^R0211]

### Measurement
- Mid-line curvature was computed at 1 mm intervals along a NURBS-smoothed mid-line extracted from 3D laser scans. [^R0273]
- The per-specimen average was a 10 % trimmed mean between the first and last weld seam. [^R0273]

### Welding distance results
- Average curvature by welding distance (2, 3, 4, 5, 6, 12 mm) was 3.155, 3.301, 1.292, 1.083, 0.358, 0.671 1/m, corresponding to radii of 0.317, 0.303, 0.774, 0.923, 2.793, 1.490 m. [^R0273]

### Distribution along the specimen
- Curvature rises before the first weld seam (about 50 mm ahead) and peaks at the first and last weld seams. [^R0273]
- The peak at the outermost seams is attributed to those seams not being re-softened or relaxed by subsequent heating. [^R0273]

### Approximation
- For low curvature the second derivative is almost equal to the curvature. [^R0512]

# Equations
- $R = \frac{1}{\kappa}$ [^R0273]: $R$ is the radius of curvature, $\kappa$ is the curvature.
- $k=\left|\frac{d^2 r(t)}{ds^2}\right|$ [^R0512]: $k$ is the curvature of parametric curve $r(t)$, $s$ is the natural arc-length parameter, $t$ is the curve parameter.

# Practical guidance
- Keep English wheel passes as parallel as possible to obtain a smooth curve. [^R0211]

# Related concepts

- [english wheel](/tooling_equipment/english-wheel.md)
- [roll pressure](/plasticity/roll-pressure.md)
- [fitment checking](/quality_defects/fitment-checking.md)
- [welding distance](/process_design_simulation/welding-distance.md)
- [springback](/springback_residual/springback.md)
- [laser scanning](/testing_characterisation/laser-scanning.md)
- [circle fitting](/testing_characterisation/circle-fitting.md)
- [curvature analysis](/testing_characterisation/curvature-analysis.md)
- [surface deflection](/springback_residual/surface-deflection.md)

[^R0211]: Mini English Wheel (), p. 6, 8, 11
[^R0273]: Form-Free Metal Shaping Using Additive Sheet Forming (ASF): Experimental Curvature Analysis and Surrogate Models for Thin Steel Sheets (), p. 6, 7, 9
[^R0512]: A robust prediction method of surface deflection using stoning simulation and curvature analysis (2015), p. 2, 3
