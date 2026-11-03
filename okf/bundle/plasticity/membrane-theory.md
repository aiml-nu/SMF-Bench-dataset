---
type: Model
title: membrane theory
description: Thin-sheet model neglecting bending stresses, relating principal stresses, curvature radii and pressure in a hydraulic bulge.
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

Thin-sheet model neglecting bending stresses, relating principal stresses, curvature radii and pressure in a hydraulic bulge.

# Key facts

- Membrane theory neglects bending stresses and is only applicable to thin sheets in the bulge test.[^R0318]
- For the axisymmetric bulge, the apex stress is related to bulge pressure, dome radius and apex thickness, so flow stress can be derived from pressure, dome radius and thickness at the dome apex.[^R0318]

# Equations

- $\frac{\sigma_1}{R_1}+\frac{\sigma_2}{R_2}=\frac{p}{t}$ — Membrane equilibrium: sigma_1, sigma_2 principal stresses, R_1, R_2 radii of curvature, p pressure, t sheet thickness.[^R0318]
- $\sigma=\frac{p R_d}{2 t_d}$ — Axisymmetric apex stress: R_d dome apex radius, t_d apex thickness, p pressure.[^R0318]
- $\bar{\sigma}=\frac{p}{2}\left(\frac{R_d}{t_d}+1\right)$ — Effective stress from Tresca criterion for the bulge, with the through-thickness normal stress -p/2 included.[^R0318]

# Related concepts

- [flow stress](/plasticity/flow-stress.md)
- [biaxial stress state](/plasticity/biaxial-stress-state.md)
- [dome radius](/formability_failure/dome-radius.md)
- [dome thickness](/formability_failure/dome-thickness.md)

[^R0318]: Determination of flow stress for sheet metal forming using the viscous pressure bulge (VPB) test (2004), p. 1, 2
