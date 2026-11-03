---
type: Model
title: reduced-order model
description: Model reducing degrees of freedom to a small number of modes m (m much less than n) that represent a lightly damped resonant response.
tags: []
sources:
- id: R0077
  resource: /references/R0077.md
  title: Structural Mechanics Module User's Guide
generated:
  by: smf-okf-builder/claude-haiku-5-5
  at: '2026-10-26T18:24:58Z'
status: draft
---

# Definition

Model reducing degrees of freedom to a small number of modes m (m much less than n) that represent a lightly damped resonant response.

# Key facts

- A system with n degrees of freedom has n-by-n mass, stiffness and damping matrices, while a reduced model with m modes has m-by-m matrices; the speed-up is significant when m is much smaller than n.[^R0077]
- Reduced-order matrices can be exported from COMSOL via the Modal Reduced Order Model study step and used outside COMSOL in larger system simulations.[^R0077]
- Using max scaling of eigenvectors makes the modal amplitude correspond to the maximum displacement of the mode, giving an equivalent mass-spring-damper system.[^R0077]

# Equations

- $M_{red}=U'^T M U',\; D_{red}=U'^T D U',\; K_{red}=U'^T K U'$ — Reduced mass, damping and stiffness matrices obtained by projecting onto m selected eigenvectors U'; each is m-by-m.[^R0077]

# Related concepts

- [modal superposition](/process_design_simulation/modal-superposition.md)
- [eigenfrequency analysis](/process_design_simulation/eigenfrequency-analysis.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 48, 52, 53
