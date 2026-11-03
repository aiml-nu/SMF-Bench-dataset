---
type: Practice
title: thermal expansion constraint
description: Boundary condition that prescribes thermal displacement at constraints so that thermal strain is represented in a structural model.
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

Boundary condition that prescribes thermal displacement at constraints so that thermal strain is represented in a structural model.

# Key facts

- Thermal strain is computed as coefficient of thermal expansion times the difference between temperature and the strain-free reference temperature.[^R0077]
- The Inherit from domain option should only be used when temperature and thermal expansion coefficient have no spatial variation and the surrounding material has the same thermal expansion as the domain.[^R0077]
- The choice of reference point only affects rigid body motion; the same reference point should usually be used for all constraints with thermal expansion.[^R0077]

# Equations

- $\varepsilon_{th} = \alpha (T - T_{ref})$ — Thermal strain; alpha is coefficient of thermal expansion, T temperature, T_ref strain-free reference temperature[^R0077]

# Related concepts

- [coefficient of thermal expansion](/rate_temperature/coefficient-of-thermal-expansion.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 519, 520
