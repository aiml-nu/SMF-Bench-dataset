---
type: Model
title: virtual joint modeling
description: Elasto-geometrical model representing robot compliance through virtual joint stiffness to predict elastic deflection under external loads.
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

Elasto-geometrical model representing robot compliance through virtual joint stiffness to predict elastic deflection under external loads.

# Key facts

- Virtual joint modeling predicts robot elastic deflection as the Jacobian times the inverse of the articular stiffness matrix times the Jacobian transpose times the external force.[^R0268]
- Determining the articular stiffness matrix is difficult for high-degree-of-freedom robots and for varying sheet material properties, which motivated a data-driven alternative.[^R0268]

# Equations

- $X_c = J(q) K_\theta^{-1} J(q)^T F_{ext}$ — deflection-based correction: J Jacobian, K_theta articular stiffness matrix, F_ext external force/torque[^R0268]

# Related concepts

- [robot stiffness](/tooling_equipment/robot-stiffness.md)
- [reaction force and torque](/tooling_equipment/reaction-force-and-torque.md)
- [deep neural network compensator](/process_design_simulation/deep-neural-network-compensator.md)

[^R0268]: Robotized Incremental Sheet Forming trajectory control using deep neural network for force/torque compensator and task-space error tracking controller (2025), p. 6
