---
type: Defect
title: tool center point error
description: Deviation between the programmed and actual forming tool position caused by elastic deflection of the robot and sheet under process forces.
tags: []
sources:
- id: R0268
  resource: /references/R0268.md
  title: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Deviation between the programmed and actual forming tool position caused by elastic deflection of the robot and sheet under process forces.

# Key facts

- Trajectory TCP position errors in robotized incremental forming mainly originate from external disturbance forces and torques generated at the tool-sheet interaction, limiting geometric accuracy.[^R0268]
- In experiments on AA5754-H11 sheet with a 6 mm tool, the maximum TCP error range increased with sheet thickness: about 1.84, 1.23, 1.41 mm (x, y, z) at 1 mm thickness, rising to about 5.24, 3.29, 3.09 mm at 2 mm thickness.[^R0268]
- Reaction forces and torques during forming were directly proportional to sheet thickness, with the same ramp-up then stabilization behaviour in the 1 mm and 1.5 mm experiments.[^R0268]

# Equations

- $X_e = X_d - X_m$ — TCP trajectory error: X_d is the programmed desired TCP position and X_m the position measured by the laser tracker[^R0268]
- $R_e = X_{e,max} - X_{e,min}$ — range of the TCP trajectory error, from its maximum and minimum values[^R0268]
- $RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n} X_{e,i}^2}$ — root mean square error of the trajectory error over n observations[^R0268]
- $E_{Mean} = \frac{1}{n}\sum_{i=1}^{n} X_{e,i}$ — mean trajectory error over n observations[^R0268]

# Related concepts

- [reaction force and torque](/tooling_equipment/reaction-force-and-torque.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)
- [laser tracker measurement](/testing_characterisation/laser-tracker-measurement.md)
- [robot stiffness](/tooling_equipment/robot-stiffness.md)

[^R0268]: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller (2025), p. 1, 3, 4
