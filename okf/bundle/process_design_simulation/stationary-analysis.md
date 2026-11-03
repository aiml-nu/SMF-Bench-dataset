---
type: Operation
title: stationary analysis
description: Structural mechanics study type for loads varying slowly enough that inertial forces are negligible (quasi-static), without explicit time dependence in the material model.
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

Structural mechanics study type for loads varying slowly enough that inertial forces are negligible (quasi-static), without explicit time dependence in the material model.

# Key facts

- A structural mechanics problem can be treated as stationary if inertial forces are negligible because loads vary slowly (quasi-static) and the material model has no explicit time dependence such as viscoelasticity or creep.[^R0077]
- A stationary problem is solvable only if the structure is sufficiently constrained; rigid body modes must not exist, so no stress-free deformation states are allowed.[^R0077]
- For nonlinear problems where the solution is path dependent or the load must be increased in small increments, a parametric continuation solver with an auxiliary sweep over a load-controlling parameter is recommended.[^R0077]

# Related concepts

- [rigid body mode](/process_design_simulation/rigid-body-mode.md)
- [time domain analysis](/process_design_simulation/time-domain-analysis.md)
- [viscoelasticity](/rate_temperature/viscoelasticity.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 35, 36
