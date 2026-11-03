---
type: Property
title: blank orientation
description: Angle at which the part is placed on the strip, which controls pitch, width and hence utilization; constrained by planar anisotropy.
tags: []
sources:
- id: R0530
  resource: /references/R0530.md
  title: Stamping strip layout for optimal raw material utilization
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Angle at which the part is placed on the strip, which controls pitch, width and hence utilization; constrained by planar anisotropy.

# Key facts

- Rotating a blank changes both its strip width and its pitch, so orientation must be optimised jointly for both.[^R0530]
- Incremental rotation at 1 or 2 degree steps can miss the true optimum, which usually falls between increments; a 0.5 degree difference was estimated to waste more than 18 tons of strip per year in one example.[^R0530]
- Technological constraints such as orientation limits due to planar anisotropy can be imposed by adding and deleting candidate event orientations.[^R0530]

# Related concepts

- [strip layout](/process_design_simulation/strip-layout.md)
- [material utilisation](/economics_sustainability/material-utilization.md)
- [planar anisotropy](/plasticity/planar-anisotropy.md)
- [incremental rotation algorithm](/process_design_simulation/incremental-rotation-algorithm.md)

[^R0530]: Stamping strip layout for optimal raw material utilization (2000), p. 1, 2, 5, 7, 8
