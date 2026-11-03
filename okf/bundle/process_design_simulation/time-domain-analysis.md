---
type: Operation
title: time domain analysis
description: Transient structural analysis required when inertial forces are not negligible or material models are time dependent such as creep or viscoelasticity.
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

Transient structural analysis required when inertial forces are not negligible or material models are time dependent such as creep or viscoelasticity.

# Key facts

- A time domain analysis is needed when inertial forces are not negligible or when the material model has time dependence such as creep or viscoelasticity.[^R0077]
- The generalized alpha solver is recommended for structural dynamics with inertia, while the BDF solver is recommended for first-order quasi-static problems such as creep and viscoelasticity.[^R0077]

# Related concepts

- [stationary analysis](/process_design_simulation/stationary-analysis.md)
- [modal superposition](/process_design_simulation/modal-superposition.md)
- [viscoelasticity](/rate_temperature/viscoelasticity.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 40, 41
