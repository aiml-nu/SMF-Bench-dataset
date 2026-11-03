---
type: Model
title: computed torque control
description: Model-based joint-space control law that uses the robot dynamic model to compute joint torques for trajectory tracking.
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

Model-based joint-space control law that uses the robot dynamic model to compute joint torques for trajectory tracking.

# Key facts

- The computed torque controller was used as the baseline low-level controller and gave RMSE of 1.18, 0.87 and 2.02 mm in x, y and z in the force compensation comparison.[^R0268]
- Its gains were tuned by trial and error while following the forming trajectory without external forces, then external forces from experiments were applied in simulation.[^R0268]

# Equations

- $\tau_J = M(q)(\ddot{q}_d + K_p q_e + K_i \int q_e dt + K_d \dot{q}_e) + C(q,\dot{q})\dot{q} + G(q)$ — joint torque: M inertia matrix, C Coriolis and centrifugal term, G gravity vector, q joint positions, q_e joint error, K_p K_i K_d PID gains[^R0268]

[^R0268]: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller (2025), p. 4, 6
