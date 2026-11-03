---
type: Property
title: dome radius
description: Radius of curvature at the apex of the bulge dome, computed from cavity diameter, dome height and cavity fillet radius.
tags: []
sources:
- id: R0318
  resource: /references/R0318.md
  title: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Radius of curvature at the apex of the bulge dome, computed from cavity diameter, dome height and cavity fillet radius.

# Key facts

- Assuming a spherical dome without a die fillet, the apex radius equals (dc squared + 4 hd squared) divided by 8 hd.[^R0318]
- Panknin found calculated apex radius agreed with measurements up to a normalised dome height hd/dc of 0.28; for larger heights the measured radius was up to 10% smaller.[^R0318]

# Equations

- $R_d=\frac{d_c^2+4h_d^2}{8h_d}$ — Apex radius of a spherical dome without fillet: dc cavity diameter, hd dome height.[^R0318]
- $R_d=\frac{(d_c/2+R_c)^2+h_d^2-2R_c h_d}{2h_d}$ — Apex radius of a spherical dome with cavity fillet radius Rc.[^R0318]

# Related concepts

- [membrane theory](/plasticity/membrane-theory.md)
- [dome thickness](/formability_failure/dome-thickness.md)
- [strain hardening index](/hardening_microstructure/strain-hardening-index.md)

[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 2
