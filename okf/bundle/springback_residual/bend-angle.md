---
type: Property
title: bend angle
description: Angle through which the sheet is bent at fracture in the v-bend test; it depends on bend severity and is not a unique material property.
tags: []
sources:
- id: R0508
  resource: /references/R0508.md
  title: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Angle through which the sheet is bent at fracture in the v-bend test; it depends on bend severity and is not a unique material property.

# Key facts

- The fracture bend angle is not a unique material metric; it is influenced by bend severity and is useful mainly for material ranking at similar bend severities.[^R0508]
- At the load threshold, the bend angle of MS1500 decreased with increasing sheet thickness, showing dependence on bend severity.[^R0508]
- Bend angle shows a first-order linear relation with uniform and total elongation, but the elongation metrics do not correlate directly with plane strain fracture strain.[^R0508]

# Equations

- $\alpha(^\circ) = 2\left[\sin^{-1}\left(\frac{R_r+R_p+t}{\sqrt{S-\sqrt{(R_r+R_p+t)^2+(R_r+L/2)^2}}}\right)+\tan^{-1}\left(\frac{S-(R_r+R_p+t)}{R_r+L/2}\right)\right]\frac{180}{\pi}$ — Bend angle from roller radius R_r, punch radius R_p, sheet thickness t, punch stroke S and roller gap L (Larour form of ISO 7438 formula).[^R0508]
- $L(mm)=2t+0.5+2(R_p-0.2)$ — Modified roller gap so that larger punches (above 0.2 mm) have enough clearance; t is thickness and R_p is punch radius in mm.[^R0508]

# Related concepts

- [vda 238-100 tight radius bend test](/testing_characterisation/vda-238-100-tight-radius-bend-test.md)
- [bend severity](/formability_failure/bend-severity.md)
- [plane strain fracture strain](/formability_failure/plane-strain-fracture-strain.md)

[^R0508]: Characterization and Prediction of Plane Strain Bendability in Advanced High-Strength Steels (2023), p. 2, 4, 10, 14, 20
