---
type: Operation
title: thermal expansion load
description: Temperature load applied via a thermal expansion subnode that induces strain proportional to temperature minus a strain-free reference temperature.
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

Temperature load applied via a thermal expansion subnode that induces strain proportional to temperature minus a strain-free reference temperature.

# Key facts

- Thermal strain is directly proportional to temperature, so a consistent approximation uses a discretization order one lower for temperature than for displacements.[^R0077]
- A load case multiplier on Thermal Expansion scales the difference between temperature and reference temperature, so thermal strain is proportional to the multiplier.[^R0077]
- Thermal Expansion nodes are exclusive per domain, so only the last one contributes and you cannot switch them by load case.[^R0077]

# Equations

- $\varepsilon_{el}=\varepsilon_{tot}-\varepsilon_{th}=\varepsilon_{tot}-\alpha(T-T_{ref})$ — Elastic strain equals total strain minus thermal strain; alpha is the thermal expansion coefficient, T the temperature, T_ref the strain-free reference temperature.[^R0077]

# Related concepts

- [hygroscopic swelling](/process_design_simulation/hygroscopic-swelling.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 63, 73
