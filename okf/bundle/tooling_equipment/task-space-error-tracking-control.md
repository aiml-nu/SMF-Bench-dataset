---
type: Operation
title: task-space error tracking control
description: Closed-loop PID correction in Cartesian space using laser tracker feedback to remove residual TCP errors not captured by feedforward compensation.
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

Closed-loop PID correction in Cartesian space using laser tracker feedback to remove residual TCP errors not captured by feedforward compensation.

# Key facts

- Combining the DNN feedforward compensator with a PID task-space error-tracking controller using laser tracker feedback reduced RMSE by about 94% in x, 89% in y and 97% in z relative to the computed torque baseline.[^R0268]
- The feedforward compensator alone cannot address material inconsistencies or thermal effects, so a closed-loop term is needed.[^R0268]

# Equations

- $X_c = X_d + \Delta X_1 + \Delta X_2$ — corrected trajectory: desired position plus feedforward deflection term and feedback error term[^R0268]

# Related concepts

- [deep neural network compensator](/process_design_simulation/deep-neural-network-compensator.md)
- [laser tracker measurement](/testing_characterisation/laser-tracker-measurement.md)
- [tool center point error](/quality_defects/tool-center-point-error.md)

[^R0268]: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller (2025), p. 5, 6, 7
