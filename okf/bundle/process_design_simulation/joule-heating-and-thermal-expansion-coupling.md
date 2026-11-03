---
type: Model
title: joule heating and thermal expansion coupling
description: Predefined multiphysics coupling combining electric current heating with thermal expansion structural response in a coupled thermal-electric-structural analysis.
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

Predefined multiphysics coupling combining electric current heating with thermal expansion structural response in a coupled thermal-electric-structural analysis.

# Key facts

- The Joule heating and thermal expansion coupling adds electromagnetic losses from the electric field as a heat source and passes solid temperature as a thermal load causing thermal expansion.[^R0077]
- Typical use is coupled analysis of actuators where electric current heats the part, and the temperature rise produces displacement through thermal expansion.[^R0077]
- When added as a predefined interface, the Solid Mechanics interface is set to quasi-static structural transient behavior and the Heat Transfer in Solids temperature shape function order is set to linear.[^R0077]
- If the physics interfaces are added one at a time instead of through the predefined coupling, the modified settings are not automatically applied.[^R0077]

# Related concepts

- [thermal expansion](/rate_temperature/thermal-expansion.md)
- [joule heating](/rate_temperature/joule-heating.md)

[^R0077]: Structural Mechanics Module User's Guide (2017), p. 842, 843, 844
