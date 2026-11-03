---
type: Phenomenon
title: follower load
description: Load whose direction or loaded area changes with deformation, contributing to structural stiffness as well as to the load vector.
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

Load whose direction or loaded area changes with deformation, contributing to structural stiffness as well as to the load vector.

# Key facts

- Pressure loads are interpreted as follower loads, so both their direction and the loaded area depend on deformation.[^R0077]
- Follower loads add a stiffness contribution, which is a physical effect rather than only a numerical artifact, and affects computed eigenfrequencies.[^R0077]
- A load defined in the default boundary system with a deformed-configuration frame behaves as a follower load; use the reference configuration to keep fixed directions.[^R0077]

# Related concepts

- [geometric nonlinearity](/process_design_simulation/geometric-nonlinearity.md)
- [contact pressure](/tribology/contact-pressure.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 134, 136
