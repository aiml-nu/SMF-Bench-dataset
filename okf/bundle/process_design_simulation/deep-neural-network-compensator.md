---
type: Equipment
title: deep neural network compensator
description: Feedforward network mapping measured external force/torque to predicted TCP elastic deflection, used to pre-correct the trajectory.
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

Feedforward network mapping measured external force/torque to predicted TCP elastic deflection, used to pre-correct the trajectory.

# Key facts

- The network takes six inputs (force/torque) and outputs three trajectory errors, with two hidden layers of 12 neurons using ReLU activation and a linear output.[^R0268]
- Training used about 120,000 samples at 1 ms sampling from experiments 1 and 2, split 80/10/10 into training, validation and test sets; best validation MSE was about 0.0038 at epoch 50.[^R0268]
- Using the feedforward DNN compensator alone reduced RMSE by about 34% in x, 61% in y and 89% in z relative to the computed torque controller.[^R0268]

# Related concepts

- [virtual joint modeling](/tooling_equipment/virtual-joint-modeling.md)
- [reaction force and torque](/tooling_equipment/reaction-force-and-torque.md)
- [task-space error tracking control](/tooling_equipment/task-space-error-tracking-control.md)

[^R0268]: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller (2025), p. 5, 6, 7
