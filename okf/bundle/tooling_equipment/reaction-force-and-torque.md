---
type: Phenomenon
title: reaction force and torque
description: Forces and torques exerted on the forming tool by the deforming sheet, measured with a six-axis force/torque sensor and used to predict robot deflection.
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

Forces and torques exerted on the forming tool by the deforming sheet, measured with a six-axis force/torque sensor and used to predict robot deflection.

# Key facts

- Reaction forces and torques rise rapidly at the start of forming and then stabilize during the process.[^R0268]
- For AA5754-H11 at 1 mm thickness, the measured force ranges were about ±365 N (Fx), ±364 N (Fy), 0 to 784 N (Fz), and torques about ±203, ±205 and ±1.8 N·m; at 2 mm the Fz range rose to 0 to 2257 N and Tx to ±639 N·m.[^R0268]
- The forming forces and torques scale roughly with sheet thickness, reflecting different workpiece material response.[^R0268]

# Equations

- $F_{ext} = [F_x, F_y, F_z, T_x, T_y, T_z]$ — external reaction force and torque vector at the tool, six components[^R0268]

# Related concepts

- [tool center point error](/quality_defects/tool-center-point-error.md)
- [six-axis force torque sensor](/testing_characterisation/six-axis-force-torque-sensor.md)
- [sheet thickness](/quality_defects/sheet-thickness.md)

[^R0268]: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller (2025), p. 3, 5
