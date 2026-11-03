---
type: Phenomenon
title: thermoelastic damping
description: Coupling where stress changes generate heat, which can matter in small structures vibrating at high frequency.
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

Coupling where stress changes generate heat, which can matter in small structures vibrating at high frequency.

# Key facts

- The reverse coupling (stress changes cause heat generation) may be important in small structures vibrating at high frequencies; otherwise the thermal-structure coupling is treated as unidirectional.[^R0077]
- The heat source from thermoelastic damping is only present when Structural Transient Behavior is set to Include inertial terms.[^R0077]
- Thermoelastic damping adds reverse coupling in which changes in stress act as a heat source, active only with inertial terms included.[^R0077]

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [thermal stress](/process_design_simulation/thermal-stress.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 173, 174, 823
