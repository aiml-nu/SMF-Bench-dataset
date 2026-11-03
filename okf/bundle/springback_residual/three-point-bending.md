---
type: Test Method
title: three-point bending
description: Three-point bending is a test and forming set-up in which a central punch loads a sheet or beam supported by two outer dies or rollers, used to measure springback and elastic recovery.
tags:
- three-point bending
- springback
- press brake
- elastic recovery
- test set-up
- beam bending
sources:
- id: R0045
  resource: /references/R0045.md
  title: Study of Anisotropic Behavior in Sheet Metal Forming
- id: R0213
  resource: /references/R0213.md
  title: 'Metal Bending 101: A Guide To Precision Sheet Bending'
- id: R0392
  resource: /references/R0392.md
  title: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition
Three-point bending loads a specimen at a central point while it rests on two outer supports. It is used as a bend test to measure springback of sheet, as a CNC press brake set-up in which a movable central anvil fine-tunes the angle, and as a beam model of elastic recovery between supports.

# Key facts

### Test set-up
- A reference specimen of 5754O was 300 mm long, 30 mm wide and 2 mm thick, with 20 mm diameter upper and lower dies, a 150 mm die gap and a 45 mm punch displacement [^R0045]
- Three-point bending with the load at the center of the span served as the reference beam model for elastic recovery analysis, with punch radius and roller radius as set-up parameters [^R0392]

### Modelling and springback
- Springback predicted by solid-element models with 2 or 4 element layers matched experiment better than shell models with 5 or 7 integration points [^R0045]

### Press brake adjustment
- A movable central anvil adjusts vertically to compensate for variations in thickness, hardness or springback [^R0213]

# Equations
No equations were given in the source notes.

# Practical guidance
- For springback prediction in this set-up, solid-element models with 2 or 4 element layers were found to match experiment better than shell models with 5 or 7 integration points [^R0045]
- Adjust the central anvil vertically to compensate for variations in thickness, hardness or springback [^R0213]

# Related concepts

- [springback](/springback_residual/springback.md)
- [Yld2000-3d](/plasticity/yld2000-3d.md)
- [finite element simulation](/process_design_simulation/finite-element-simulation.md)
- [press brake](/tooling_equipment/press-brake.md)
- [air bending](/tooling_equipment/air-bending.md)

[^R0045]: Study of Anisotropic Behavior in Sheet Metal Forming (2024), p. 9, 11
[^R0213]: Metal Bending 101: A Guide To Precision Sheet Bending (), p. 13
[^R0392]: Analytical Method for Elastic Recovery Prediction of Air Bending Sheet (2023), p. 3, 4
