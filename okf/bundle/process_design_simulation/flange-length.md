---
type: Property
title: flange length
description: Flange length is the straight length of a flange beyond the bend, which must be long enough for the press brake die to hold and form it.
tags:
- flange length
- press brake
- bending
- springback
- edge strain
- sheet metal
sources:
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0513
  resource: /references/R0513.md
  title: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Flange length is the minimum straight length of a flange that must be available to be held and formed by the press brake die. It is the length of the flange beyond the bend. In the studied tests, longer flanges reduced peak edge strain, bow and, mostly, springback.

# Key facts

### Design rules
- A rule of thumb sets flange height at least four times the sheet thickness and the bend radius, so the die has enough material to press against [^R0213].
- Two adjacent bends should be separated by a length at least equal to the minimum flange length [^R0213].

### Tested values and effects
- Flange lengths tested were 36 mm and 48.5 mm [^R0513].
- A longer flange gives a larger radius of curvature of the flange edge, which reduces bending strain and hence edge strain [^R0513].

# Practical guidance
- Make the flange height at least four times the sheet thickness and the bend radius so the die has enough material to press against [^R0213].
- Keep the separation between two adjacent bends at least equal to the minimum flange length [^R0213].

# Related concepts

- [press brake](/tooling_equipment/press-brake.md)
- [bend relief](/process_design_simulation/bend-relief.md)
- [chamfer](/quality_defects/chamfer.md)
- [longitudinal edge strain](/formability_failure/longitudinal-edge-strain.md)
- [longitudinal bow](/quality_defects/longitudinal-bow.md)
- [springback](/springback_residual/springback.md)

[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 28, 30
[^R0513]: The effect of process and geometric parameters on longitudinal edge strain and product defects in cold roll forming (2017), p. 3, 6
